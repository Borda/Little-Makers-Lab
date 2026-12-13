"""Model the paired bottles for the scarf experiment.

Purpose: Check the water level and how a folded scarf sits on one of two matching bottles.
Scope: Dimensions in centimetres come from the studio's copy of dimensions.yaml. The bottle,
    cap and water have separate profiles. Each wrap is an annular band with a ribbed surface.
    The simplified cloth omits the tucked end. No thermal transfer or melting is simulated.
Usage: Run make model homemade-thermos or make render homemade-thermos at the repository root.
Outputs: Add the checked pair and tabletop to the shared studio and print their measurements.
Failure: Raise ValueError if either fill, cap, optional cube or wrap fails its fit check.
Used by: tools/studio.py for standalone and illustrated publication builds.
"""

from math import cos, hypot, isclose, sin, sqrt, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 256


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

    surface = material("Warm limestone", (0.73, 0.68, 0.54), (4, 4, 4), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0)
    for pos, power, size in [((-20, -18, 26), 9000, 15), ((12, 12, 20), 5500, 12)]:
        light(pos, Vector((0, 0, 5)), power, size)
