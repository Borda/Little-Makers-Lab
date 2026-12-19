"""Show a brush beside a row of paper flowers used to model pollen transfer.

Purpose: Illustrate one yellow paint source and three equal receiving centres in the same visit order.
    Also measure the optional egg-carton flowers on straw stems and the cotton-bud bee from the craft page.
Scope: Build the paper, drawn flowers, paint drop and brush using illustrative sizes in centimetres.
    The scene shows the setup before a trial and leaves receiving centres blank.
    The egg-carton flowers are checked for the narrowest and widest assumed cup and hidden from the render.
Usage: Run make model flower-pollination or make lab flower-pollination from the repository root.
Outputs: Add the parts and tabletop to the shared studio and report the flower and brush clearances.
    Report the cup spans and gaps, the disc fit, the stem height and the cotton-bud reach for each cup size.
Failure: Raise ValueError if the flowers touch, a petal falls outside the sheet, or a brush misses the paint target in width.
    Raise ValueError if two cups touch, a disc misses its cup, a stem leaves the box or the bud cannot reach a centre.
Used by: tools/studio.py when it saves the Blender scene and renders the opening.
"""

from itertools import pairwise
from math import cos, pi, sin

import bpy
from geometry import flat_disc, mesh_bounds, mesh_object, smooth_cylinder
from studio import box, dimensions, light, material

#: Smallest space between neighbouring cups so that a tap on one flower cannot brush the next.
MIN_CUP_GAP = 0.8
#: Smallest margin of bare cup bottom left round the white disc so that it lies flat and stays visible.
MIN_DISC_MARGIN = 0.2
#: Smallest margin of box top left beyond the outer cups so that every stem hole has card round it.
MIN_BOX_MARGIN = 1.5
#: Shortest stem left above the box so that the cups sit clear of its top.
MIN_STEM = 5.0
#: Shortest tape leg running down the straw on each side of the cup bottom.
MIN_TAPE_LEG = 1.0
#: Smallest gap between the fingers on the bud and the highest petal tip.
MIN_FINGER_CLEARANCE = 1.0


def _disc(name, x, y, z, radius, depth, pigment):
    """Place ink, a pale centre or a drop as a shallow round mesh."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(pigment)
    return obj


def _width(mesh, axis):
    """Read the extent of the generated mesh along a local axis."""
    coords = [vertex.co[axis] for vertex in mesh.data.vertices]
    return max(coords) - min(coords)


def _petal_drop(angle: float, petals: int, notch: float) -> float:
    """Return how far the cut rim sits below the uncut rim at one angle round the cup.

    Args:
        angle: Angle round the cup axis in radians.
        petals: Number of petals cut into the rim.
        notch: Depth of each notch between two petals.

    Returns:
        Drop below the rim in centimetres, zero at a petal tip and the full notch between petals.

    Examples:
        >>> _petal_drop(0, 6, 1.2)
        0.0
        >>> round(_petal_drop(pi / 6, 6, 1.2), 6)
        1.2
    """
    return notch * ((1 - cos(petals * angle)) / 2) ** 4


def _check_layout(d: dict, rim: float) -> dict[str, float]:
    """Check the planned egg-carton flower row before building it.

    Args:
        d: Lab dimensions in centimetres.
        rim: Outer rim diameter of the cups.

    Returns:
        The planned gap between cups, disc margin, box margin, stem above the box and tape leg.

    Raises:
        ValueError: If the cups touch, a disc misses the cup bottom, a stem leaves the box, a stem is too short
            or the tape cannot reach down the straw.

    Examples:
        >>> d = {"flower_centres": [-9, -3, 3, 9], "cup_bottom": 2.6, "cup_wall": 0.15, "centre_disc": 2.0,
        ...      "shoe_box": [30, 18, 10], "straw": [21, 0.6], "stem_tape": [6, 1.8]}
        >>> {key: round(value, 2) for key, value in _check_layout(d, 5.0).items()}
        {'gap': 1.0, 'disc': 0.3, 'box': 3.5, 'stem': 11, 'tape': 1.55}
    """
    centres = d["flower_centres"]
    length, width, height = d["shoe_box"]
    spacing = min(b - a for a, b in pairwise(centres))
    planned = {
        "gap": spacing - rim,
        "disc": (d["cup_bottom"] - d["centre_disc"]) / 2,
        "box": min(length / 2 - max(abs(x) for x in centres), width / 2) - rim / 2,
        "stem": d["straw"][0] - height,
        "tape": (d["stem_tape"][0] - d["cup_bottom"] - 2 * d["cup_wall"]) / 2,
    }
    if planned["gap"] < MIN_CUP_GAP:
        raise ValueError("Neighbouring egg-carton cups must not touch")
    if planned["disc"] < MIN_DISC_MARGIN:
        raise ValueError("The white disc must lie flat inside the cup bottom")
    if planned["box"] < MIN_BOX_MARGIN:
        raise ValueError("Every stem hole needs box card round it")
    if planned["stem"] < MIN_STEM:
        raise ValueError("The stems must lift the cups clear of the box")
    if planned["tape"] < MIN_TAPE_LEG:
        raise ValueError("Each tape strip must reach down the straw on both sides")
    return planned


def _cup(name: str, centre: tuple, rim: float, d: dict, surface: bpy.types.Material) -> bpy.types.Object:
    """Model one egg-carton cup with notched petals and a flat inner bottom.

    Args:
        name: Blender object name.
        centre: Centre of the outer bottom in centimetres.
        rim: Outer rim diameter.
        d: Lab dimensions in centimetres.
        surface: Material for the pulp.

    Returns:
        A closed shell with outer, inner, rim and both bottom faces.

    Examples:
        >>> cup = _cup("Cup", (0, 0, 21), 5.0, d, pulp)  # doctest: +SKIP
    """
    x, y, z = centre
    sides, rings, wall = 96, 10, d["cup_wall"]
    inner_bottom, depth = d["cup_bottom"] / 2, d["cup_depth"]
    vertices = []
    for offset, base in ((wall, 0.0), (0.0, wall)):
        for ring in range(rings):
            t = ring / (rings - 1)
            for side in range(sides):
                angle = 2 * pi * side / sides
                top = depth - _petal_drop(angle, d["petals"], d["petal_notch"])
                radius = inner_bottom + offset + t * (rim / 2 - wall - inner_bottom)
                vertices.append((x + radius * cos(angle), y + radius * sin(angle), z + base + t * (top - base)))
    inner = rings * sides
    faces: list[tuple[int, ...]] = []
    for ring in range(rings - 1):
        for side in range(sides):
            a, b = ring * sides + side, ring * sides + (side + 1) % sides
            faces.append((a, b, b + sides, a + sides))
            faces.append((inner + a + sides, inner + b + sides, inner + b, inner + a))
    top_ring = (rings - 1) * sides
    faces.extend(
        (top_ring + side, top_ring + (side + 1) % sides, inner + top_ring + (side + 1) % sides, inner + top_ring + side)
        for side in range(sides)
    )
    faces.append(tuple(reversed(range(sides))))
    faces.append(tuple(inner + side for side in range(sides)))
    return mesh_object(name, vertices, faces, surface)


def _stem(d: dict, x: float, finishes: dict) -> list[bpy.types.Object]:
    """Stand one straw on the table through the box and tape a cup to its top.

    Args:
        d: Lab dimensions in centimetres.
        x: Position of the stem along the box.
        finishes: Materials keyed by part.

    Returns:
        The straw, the cup and four tape pieces.

    Examples:
        >>> parts = _stem(d, -9, finishes)  # doctest: +SKIP
    """
    length, diameter = d["straw"]
    tape_length, tape_width = d["stem_tape"]
    bottom = d["cup_bottom"] + 2 * d["cup_wall"]
    leg = (tape_length - bottom) / 2
    straw = smooth_cylinder(f"Straw at {x:g}", (x, 0, length / 2), diameter / 2, length, finishes["straw"], sides=32)
    parts = [straw, _cup(f"Cup at {x:g}", (x, 0, length), d["cup_rim"], d, finishes["pulp"])]
    for turn, (sx, sy) in enumerate(((tape_width, bottom), (bottom, tape_width))):
        parts.append(box(f"Tape {turn} under cup at {x:g}", (x, 0, length - 0.01), (sx, sy, 0.02), finishes["tape"], 0))
        for sign in (-1, 1):
            ox, oy = (0, sign) if turn == 0 else (sign, 0)
            off = diameter / 2 + 0.01
            size = (tape_width if turn == 0 else 0.02, 0.02 if turn == 0 else tape_width, leg)
            centre = (x + ox * off, oy * off, length - 0.02 - leg / 2)
            parts.append(box(f"Tape {turn} leg {sign} at {x:g}", centre, size, finishes["tape"], 0))
    return parts


def _cotton_bud(d: dict, x: float, z: float, finishes: dict) -> tuple[list[bpy.types.Object], float]:
    """Hold a cotton bud upright with its lower tip touching the donor centre.

    Args:
        d: Lab dimensions in centimetres.
        x: Position of the donor flower along the box.
        z: Height of the paint drop top.
        finishes: Materials keyed by part.

    Returns:
        The stick and both cotton tips, and the measured tip width.

    Examples:
        >>> parts, tip = _cotton_bud(d, -9, 21.3, finishes)  # doctest: +SKIP
    """
    length, tip_width, tip_length = d["cotton_bud"]
    stick = smooth_cylinder("Bud stick", (x, 0, z + length / 2), 0.12, length - tip_length, finishes["stick"], sides=24)
    parts = [stick]
    for end, height in (("lower", z + tip_length / 2), ("upper", z + length - tip_length / 2)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(x, 0, height))
        tip = bpy.context.object
        tip.name = f"Bud {end} tip"
        tip.scale = (tip_width / 2, tip_width / 2, tip_length / 2)
        tip.data.materials.append(finishes["cotton"])
        parts.append(tip)
    bpy.context.view_layer.update()
    (x0, x1), _, _ = mesh_bounds(parts[1])
    return parts, x1 - x0


def _measure_row(d: dict, parts: list[bpy.types.Object], drop: float) -> dict[str, float]:
    """Measure the built cups and the bud reach from the evaluated meshes.

    Args:
        d: Lab dimensions in centimetres.
        parts: Cups first, in visiting order, then the cotton-bud parts.
        drop: Width of the paint drop on the donor disc.

    Returns:
        Measured cup span, smallest gap, petal top height and finger clearance above the petals.

    Raises:
        ValueError: If two cups touch, the bud tip is wider than the paint or the fingers reach the petals.

    Examples:
        >>> _measure_row(d, cups + bud, 1.0)  # doctest: +SKIP
    """
    cups, bud = parts[:4], parts[4:]
    spans = [mesh_bounds(cup) for cup in cups]
    gaps = [right[0][0] - left[0][1] for left, right in pairwise(spans)]
    petal_top = max(z1 for _, _, (_, z1) in spans)
    bud_top = mesh_bounds(bud[2])[2][1]
    clearance = bud_top - d["bud_grip"] - petal_top
    if min(gaps) < MIN_CUP_GAP:
        raise ValueError("The built cups come too close together")
    if clearance < MIN_FINGER_CLEARANCE:
        raise ValueError("Fingers on the cotton bud would touch the petals")
    if d["cotton_bud"][1] >= drop:
        raise ValueError("The cotton-bud tip must fit on the yellow paint drop")
    return {"span": spans[0][0][1] - spans[0][0][0], "gap": min(gaps), "top": petal_top, "fingers": clearance}


def _egg_carton_flowers(d: dict, finishes: dict, drop: float) -> None:
    """Check the egg-carton flower row for the narrowest and widest cup, then hide it from the render.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials keyed by part.
        drop: Width of the paint drop on the donor disc.

    Raises:
        ValueError: If any planned or measured clearance fails.

    Examples:
        >>> _egg_carton_flowers(d, finishes, 1.0)  # doctest: +SKIP
    """
    length, width, height = d["shoe_box"]
    discs = d["trials"] * len(d["flower_centres"])
    for rim in d["cup_rims"]:
        planned = _check_layout(d, rim)
        row = dict(d, cup_rim=rim)
        shoe_box = box("Upturned shoe box", (0, 0, height / 2), (length, width, height), finishes["box"], 0.1)
        stems = [_stem(row, x, finishes) for x in d["flower_centres"]]
        disc_z = d["straw"][0] + d["cup_wall"] + d["disc_thickness"] / 2
        centres = [
            flat_disc(
                f"White disc at {x:g}", (x, 0, disc_z), d["centre_disc"] / 2, d["disc_thickness"], finishes["disc"]
            )
            for x in d["flower_centres"]
        ]
        donor = d["flower_centres"][0]
        paint = flat_disc("Paint on donor disc", (donor, 0, disc_z + 0.06), drop / 2, 0.11, finishes["paint"])
        bud, tip = _cotton_bud(d, donor, disc_z + 0.115, finishes)
        bpy.context.view_layer.update()
        measured = _measure_row(d, [parts[1] for parts in stems] + bud, drop)
        for part in [shoe_box, paint, *centres, *bud, *(part for parts in stems for part in parts)]:
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Egg-carton cups {rim} cm: span {measured['span']:.2f} cm, gap {measured['gap']:.2f} cm "
            f"(planned {planned['gap']:.2f}), disc margin {planned['disc']:.2f} cm, box margin {planned['box']:.2f} cm, "
            f"stem above box {planned['stem']:.1f} cm, tape leg {planned['tape']:.2f} cm, petal tips "
            f"{measured['top']:.2f} cm above the table, fingers {measured['fingers']:.2f} cm above the petals, "
            f"bud tip {tip:.2f} cm on a {drop:.2f} cm drop"
        )
    print(f"Egg-carton supply: {len(d['flower_centres'])} cups, {discs} white discs of {d['centre_disc']} cm")


def assemble() -> None:
    """Stage a row of equal flowers and verify the four printed footprints."""
    d = dimensions()
    width, length, paper_depth = d["paper"]
    centres = d["flower_centres"]
    cy = d["flower_y"]
    offset, petal_radius, centre_radius = d["petal_offset"], d["petal_radius"], d["centre_radius"]
    if len(centres) != 4:
        raise ValueError("A strip needs one donor and three receivers")
    cx = max(abs(x) for x in centres)
    if cx + offset + petal_radius >= width / 2 or abs(cy) + offset + petal_radius >= length / 2:
        raise ValueError("A flower lies outside the paper")

    table = material("Dark teal worktop", (0.055, 0.27, 0.26), (3, 4, 5), 0.013)
    paper = material("White drawing paper", (0.85, 0.83, 0.73), (16, 16, 16), 0.007)
    violet = material("Violet pencil", (0.36, 0.16, 0.53), (28, 28, 28), 0.008)
    centre_colour = material("Uncoloured centre", (0.89, 0.88, 0.78), (14, 14, 14), 0.005)
    yellow = material("Golden yellow paint", (0.88, 0.49, 0.014), (12, 12, 12), 0.007, 0.31)
    box("Table", (0, 0, -1), (76, 64, 2), table, 0)
    box("Drawing paper", (0, 0, paper_depth / 2), tuple(d["paper"]), paper, 0)

    last_edge = -width / 2
    for index, cx in enumerate(centres, start=1):
        # Use a single ink surface so overlapping petals cannot share the same render plane.
        outline = []
        for point in range(120):
            angle = 2 * pi * point / 120
            radius = offset + petal_radius * (0.50 + 0.50 * cos(6 * angle))
            outline.append((cx + radius * cos(angle), cy + radius * sin(angle), paper_depth + 0.014))
        bloom = bpy.data.meshes.new(f"Flower {index} outline")
        bloom.from_pydata(outline, [], [tuple(range(len(outline)))])
        bloom.update()
        flower = bpy.data.objects.new(f"Flower {index}", bloom)
        bpy.context.collection.objects.link(flower)
        bloom.materials.append(violet)
        left, right = min(v.co.x for v in bloom.vertices), max(v.co.x for v in bloom.vertices)
        if left <= last_edge or right >= width / 2:
            raise ValueError("Flowers must stay separate inside the strip")
        centre = _disc(f"Centre {index}", cx, cy, paper_depth + 0.029, centre_radius, 0.023, centre_colour)
        print(
            f"Flower {index}: span {right - left:.2f} cm, gap at left {left - last_edge:.2f} cm, "
            f"centre {_width(centre, 0):.2f} cm"
        )
        last_edge = right

    paint = _disc("Paint on donor centre", centres[0], cy, paper_depth + 0.08, centre_radius * 0.66, 0.12, yellow)
    handle_colour = material("Ochre wood", (0.73, 0.33, 0.064), (8, 3, 8), 0.009)
    ferrule_colour = material("Brushed aluminium", (0.53, 0.6, 0.65), (16, 7, 9), 0.004)
    bristle_colour = material("Dry brown bristles", (0.15, 0.065, 0.026), (8, 18, 19), 0.015)
    box("Paintbrush handle", (1.45, -1.72, 0.37), (8.5, 0.61, 0.61), handle_colour, 0.27)
    box("Ferrule", (-3.54, -1.72, 0.37), (1.5, 0.76, 0.61), ferrule_colour, 0.17)
    tip = box("Brush tip", (-4.65, -1.72, 0.29), (0.73, 0.56, 0.45), bristle_colour, 0.17)
    tip_width = _width(tip, 1)
    if tip_width >= _width(paint, 1):
        raise ValueError("The brush tip must fit on the yellow paint spot")
    print(f"Brush tip {tip_width:.2f} cm, source spot {_width(paint, 1):.2f} cm")

    # The optional egg-carton flowers replace the paper strip on the same table, so they stay out of the opening render.
    finishes = {
        "pulp": material("Grey egg-carton pulp", (0.55, 0.52, 0.47), (20, 20, 20), 0.02),
        "straw": material("Green paper straw", (0.18, 0.45, 0.2), (12, 12, 12), 0.006),
        "tape": material("Clear tape", (0.85, 0.8, 0.45), (8, 8, 8), 0.002),
        "box": material("Kraft shoe box", (0.55, 0.36, 0.2), (16, 16, 16), 0.012),
        "disc": centre_colour,
        "paint": yellow,
        "stick": material("White bud stick", (0.86, 0.86, 0.84), (8, 8, 8), 0.004),
        "cotton": material("Cotton wool", (0.93, 0.93, 0.92), (40, 40, 40), 0.03),
    }
    _egg_carton_flowers(d, finishes, _width(paint, 1))
    light((-20, -14, 29), (0, 0, 0), 6600, 15)
    light((10, 9, 24), (0, 0, 0), 3500, 15)
