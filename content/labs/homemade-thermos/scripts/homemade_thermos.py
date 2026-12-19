"""Model the paired bottles for the scarf experiment.

Purpose: Check the water level and how a folded scarf sits on one of two matching bottles.
    Check the optional bottle-in-bottle flasks packed with cotton wool, foil or bubble wrap.
Scope: Dimensions in centimetres come from the studio's copy of dimensions.yaml. The bottle,
    cap and water have separate profiles. Each wrap is an annular band with a ribbed surface.
    The simplified cloth omits the tucked end. Each packing is a solid pad under the small bottle
    and a band round it, so loose fibres, crumples and bubbles are idealised. No thermal transfer
    or melting is simulated.
Usage: Run make model homemade-thermos or make render homemade-thermos at the repository root.
Outputs: Add the checked pair and tabletop to the shared studio and print their measurements.
    The flasks are measured for the narrowest and widest large bottle and hidden from the render.
Failure: Raise ValueError if either fill, cap, optional cube, wrap or flask fails its fit check.
Used by: tools/studio.py for standalone and illustrated publication builds.
"""

from math import cos, floor, hypot, isclose, pi, sin, sqrt, tau

import bpy
from geometry import check_length, mesh_bounds
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 256
#: The packing needs at least this much room round the small bottle to push it down evenly.
MIN_GAP = 1.0
#: A thinner pad would leave the small bottle almost on the large bottle's floor.
MIN_PAD = 1.0
#: Fingers need this much of the cap above the cut edge to open it for a reading.
MIN_GRIP = 1.0
#: Neighbouring flasks keep this much space so each one can be lifted alone.
MIN_FLASK_GAP = 1.0
#: Bubble wrap needs at least two turns to fill the gap without slipping down.
MIN_TURNS = 2
#: Base thickness of the large bottle, matching the small bottle's floor.
CUP_FLOOR = 0.25
FILLINGS = ("Cotton wool", "Crumpled foil", "Bubble wrap")


def _revolve(name, x, profile, finish, *, ribs=0, amplitude=0):
    """Turn a radial profile into a hollow band or a vessel with solid end discs."""
    points = []
    for radius, z in profile:
        for i in range(SIDES):
            angle = tau * i / SIDES
            r = radius + amplitude * (1 - cos(ribs * angle)) if radius == profile[0][0] else radius
            points.append((x + r * cos(angle), r * sin(angle), z))

    # A closed profile surrounds an opening. For a solid base, cap the first and last rings.
    closed = profile[0] == profile[-1]
    if closed:
        points = points[:-SIDES]
    faces = []
    for a in range((len(profile) - 1) * SIDES):
        b = a + 1 if (a + 1) % SIDES else a + 1 - SIDES
        faces.append((a, b, (b + SIDES) % len(points), (a + SIDES) % len(points)))
    if not closed:
        faces.extend([tuple(reversed(range(SIDES))), tuple(range(len(points) - SIDES, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _bottle(d, x, plastic, water, lid):
    """Measure the water against the inner floor and check that the cap seats on the rim."""
    r, n, t = d["radius"], d["neck_radius"], d["wall"]
    h, top = d["shoulder"], d["rim"]
    if not 0 < t < n < r or not t < d["fill"] < h < top - d["cap_height"]:
        raise ValueError("Keep the water below the shoulder and allow room for the cap")
    profile = [
        (r - 0.25, 0),
        (r - 0.05, 0.08),
        (r, 0.25),
        (r, h),
        (r - 0.1, h + 0.3),
        (n, h + 0.8),
        (n, top),
        (n - t, top),
        (n - t, h + 0.8 - t),
        (r - t, h - t),
        (r - t, 0.25),
    ]
    shell = _revolve("Clear bottle", x, profile, plastic)
    level = 0.25 + d["fill"]
    liquid = _revolve("Cold water", x, [(r - t, 0.25), (r - t, level)], water)
    base = top - d["cap_height"] + 0.2
    cap = _revolve(
        "Fluted cap",
        x,
        [
            (n + 0.2, base),
            (n + 0.2, top + 0.12),
            (n + 0.13, top + 0.2),
            (n, top),
            (n, base),
            (n + 0.2, base),
        ],
        lid,
        ribs=64,
        amplitude=0.025,
    )
    # Close the centre of the hollow cap with a disc resting directly on the rim.
    disc = _revolve("Cap top", x, [(n, top), (n + 0.13, top + 0.2)], lid)
    floor = shell.data.vertices[-1].co.z
    depth = max(v.co.z for v in liquid.data.vertices) - floor
    opening = 2 * (shell.data.vertices[7 * SIDES].co.x - x)
    if opening <= sqrt(2) * d["ice_edge"] or depth + floor + d["ice_edge"] >= top:
        raise ValueError("Allow the optional ice cube to pass through the mouth and fit below the lid")
    for actual, expected in (
        (depth, d["fill"]),
        (liquid.data.vertices[0].co.z, floor),
        (liquid.data.vertices[0].co.x, shell.data.vertices[-SIDES].co.x),
        (disc.data.vertices[0].co.z, max(v.co.z for v in shell.data.vertices)),
        (cap.data.vertices[-SIDES].co.x, shell.data.vertices[6 * SIDES].co.x),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"Bottle fit failed at {actual:g} cm, expected {expected:g} cm")
    print(f"Bottle at {x:g} cm: water {depth:g} cm, opening {opening:g} cm, lid at {top:g} cm")
    return shell


def _cup(d: dict, x: float, radius: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Model the cut base of a large bottle as an open cup with a solid floor.

    Args:
        d: Lab dimensions in centimetres.
        x: Centre of the cup along the table.
        radius: Outer radius of the large bottle.
        finish: Material of the clear plastic.

    Returns:
        The cup mesh, rim at the cut height.

    Examples:
        >>> _cup(d, 40, 5, plastic)  # doctest: +SKIP
    """
    wall, height = d["outer_wall"], d["cup_height"]
    profile = [
        (radius - 0.25, 0),
        (radius - 0.05, 0.08),
        (radius, CUP_FLOOR),
        (radius, height),
        (radius - wall, height),
        (radius - wall, CUP_FLOOR),
    ]
    return _revolve("Cut large bottle", x, profile, finish)


def _packing(d: dict, x: float, radii: tuple[float, float], pad: float, finish: bpy.types.Material) -> list:
    """Fill the cup floor with a pad and the gap round the small bottle with a band of one packing.

    Args:
        d: Lab dimensions in centimetres.
        x: Centre of the flask along the table.
        radii: Outer radius of the small bottle and inner radius of the cup.
        pad: Thickness of the packing under the small bottle.
        finish: Material of the packing.

    Returns:
        The pad and the band.

    Examples:
        >>> _packing(d, 40, (3.6, 4.95), 1.15, cotton)  # doctest: +SKIP
    """
    inner, outer = radii
    top = CUP_FLOOR + pad
    base = _revolve("Packing pad", x, [(outer, CUP_FLOOR), (outer, top)], finish)
    ring = [(outer, top), (outer, d["cup_height"]), (inner, d["cup_height"]), (inner, top), (outer, top)]
    return [base, _revolve("Packing band", x, ring, finish)]


def _check_flask(d: dict, parts: list, cup: bpy.types.Object, pad: float) -> tuple[float, float]:
    """Check that the small bottle rests on its pad, its shoulder meets the cut edge and the cap clears it.

    Args:
        d: Lab dimensions in centimetres.
        parts: The small bottle's shell, water and cap, already lifted onto the pad.
        cup: The cut large bottle around them.
        pad: Thickness of the packing under the small bottle.

    Returns:
        The gap round the small bottle and the cap height above the cut edge.

    Raises:
        ValueError: If the bottle misses the pad, the gap is too narrow or the cap sits too low.

    Examples:
        >>> _check_flask(d, parts, cup, 1.15)  # doctest: +SKIP
    """
    shell = next(part for part in parts if part.name.startswith("Clear bottle"))
    cap = next(part for part in parts if part.name.startswith("Fluted cap"))
    (left, right), _, (bottom, _) = mesh_bounds(shell)
    (cup_left, cup_right), _, (_, rim) = mesh_bounds(cup)
    check_length("Small bottle on its pad", bottom, CUP_FLOOR + pad)
    check_length("Cut edge", rim, d["cup_height"])
    shoulder = (shell.matrix_world @ shell.data.vertices[3 * SIDES].co).z
    check_length("Shoulder level with the cut edge", shoulder, d["cup_height"])
    gap = (cup_right - cup_left) / 2 - d["outer_wall"] - (right - left) / 2
    grip = mesh_bounds(cap)[2][0] - rim
    if gap < MIN_GAP or grip < MIN_GRIP:
        raise ValueError(f"Leave {MIN_GAP:g} cm for packing and {MIN_GRIP:g} cm of cap above the cut edge")
    return gap, grip


def _flasks(d: dict, finishes: tuple) -> None:
    """Check the three packed flasks for the narrowest and widest large bottle, then hide them.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the plastic, water and lid.

    Raises:
        ValueError: If a flask fails its fit check or the cut misses the straight wall.

    Examples:
        >>> _flasks(d, (plastic, water, lid))  # doctest: +SKIP
    """
    height, (_, gauge) = d["cup_height"], d["gauge"]
    pad = height - d["shoulder"] - CUP_FLOOR
    check_length("Marking strip", gauge, height)
    if pad < MIN_PAD or height >= d["outer_straight"]:
        raise ValueError("Cut the large bottle on its straight wall, high enough for a packing pad")
    packings = (
        material("Cotton wool", (0.95, 0.94, 0.9), (30, 30, 30), 0.05, 0.9),
        material("Kitchen foil", (0.8, 0.82, 0.85), (6, 6, 6), 0.3, 0.25),
        material("Bubble wrap", (0.75, 0.9, 0.95), (2, 2, 2), 0.1, 0.1),
    )
    for k, diameter in enumerate(d["outer_diameters"]):
        radius = diameter / 2
        if d["flask_spacing"] - diameter < MIN_FLASK_GAP:
            raise ValueError("Keep a gap between neighbouring flasks")
        for i, (name, finish) in enumerate(zip(FILLINGS, packings, strict=True)):
            x = 40 + (3 * k + i) * d["flask_spacing"]
            before = set(bpy.data.objects)
            cup = _cup(d, x, radius, finishes[0])
            _bottle(d, x, *finishes)
            bottle = [part for part in bpy.data.objects if part not in before and part is not cup]
            for part in bottle:
                part.location.z = CUP_FLOOR + pad
            bpy.context.view_layer.update()
            gap, grip = _check_flask(d, bottle, cup, pad)
            inner = radius - d["outer_wall"]
            fill = _packing(d, x, (d["radius"], inner), pad, finish)
            volume = pi * (inner**2 - d["radius"] ** 2) * (height - CUP_FLOOR - pad) + pi * inner**2 * pad
            turns = floor(gap / d["bubble_layer"])
            if turns < MIN_TURNS:
                raise ValueError("The gap must take at least two turns of bubble wrap")
            for part in [cup, *bottle, *fill]:
                part.hide_render = True
                part.hide_set(True)
            print(
                f"Flask, {diameter} cm large bottle, {name.lower()}: gap {gap:.2f} cm, pad {pad:.2f} cm, "
                f"cap {grip:.2f} cm above the cut edge, packing {volume:.0f} cm³, {turns} bubble-wrap turns fit"
            )


def assemble() -> None:
    """Check both bottles and each wrap, including the extra layer in the challenge."""
    d = dimensions()
    x = d["spacing"] / 2
    plastic = material("Clear plastic", (0.54, 0.89, 0.99), (1, 1, 1), 0, 0.16)
    plastic.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.28
    water = material("Water blue", (0.025, 0.44, 0.83), (1, 1, 1), 0, 0.13)
    lid = material("Deep teal", (0.006, 0.18, 0.2), (4, 4, 4), 0.008, 0.29)
    bare = _bottle(d, -x, plastic, water, lid)
    wrapped = _bottle(d, x, plastic, water, lid)
    wool = material("Coral wool", (0.83, 0.067, 0.032), (15, 15, 22), 0.09)
    cream = material("Cream wool", (0.99, 0.8, 0.43), (15, 15, 22), 0.09)
    radius = max(v.co.x for v in wrapped.data.vertices) - x
    height = d["shoulder"]
    thickness = d["scarf_layer"]
    if thickness < 0.2 or d["wraps"] < 1:
        raise ValueError("A folded layer must accommodate the raised ribs")
    for i in range(1, d["wraps"] + 2):
        r = radius + thickness
        profile = [(r - 0.1, z) for z in (0, 0.85, 1.15, 1.5, 2.2, height - 1, height - 0.65, height)]
        profile.extend([(radius, height), (radius, 0), profile[0]])
        layer = _revolve(f"Scarf layer {i}", x, profile, wool, ribs=64, amplitude=0.05)
        layer.data.materials.append(cream)
        for face in layer.data.polygons:
            if face.index // SIDES in (1, 3, 5):
                face.material_index = 1
        inner = min(hypot(v.co.x - x, v.co.y) for v in layer.data.vertices)
        outside = max(hypot(v.co.x - x, v.co.y) for v in layer.data.vertices)
        gap = min(v.co.x for v in layer.data.vertices) - max(v.co.x for v in bare.data.vertices)
        if gap <= 0 or not isclose(inner, radius, abs_tol=0.00001) or not isclose(outside, r, abs_tol=0.00001):
            raise ValueError("Each layer must meet the previous surface and clear the bare bottle")
        print(f"Layer {i}: radii {inner:g}–{outside:g} cm, gap to bare bottle {gap:g} cm")
        radius = outside
        if i > d["wraps"]:
            bpy.data.objects.remove(layer, do_unlink=True)
    _flasks(d, (plastic, water, lid))

    surface = material("Warm limestone", (0.73, 0.68, 0.54), (4, 4, 4), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0)
    for pos, power, size in [((-20, -18, 26), 9000, 15), ((12, 12, 20), 5500, 12)]:
        light(pos, Vector((0, 0, 5)), power, size)
