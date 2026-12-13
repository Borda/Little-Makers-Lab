"""Show the first ten caps beside the clear cup.

Purpose: Let children recognise one group of ten as two rows of five.
Scope: Use the example centimetres in out/geometry.json and equal, upright caps. Packing in seven
    vertical stacks demonstrates a possible fit. The scene cannot predict how loose caps settle.
Usage: Run make model estimating-quantities or make render estimating-quantities at the repository root.
Outputs: Add the cup, 24 caps, worktop and lights to the studio. Print clearance for the full supply
    and check the counted group before saving the scene with 14 caps remaining in the cup.
Failure: Raise ValueError if the cap meshes overlap, lose support or exceed the available space.
Used by: The shared Blender studio for model checks and both illustrated opening views.
"""

from itertools import combinations
from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _shell(name, profile, finish, fluted=False):
    """Turn a radial section into a hollow cup or an inverted, ribbed cap."""
    n = 144
    vertices = []
    faces = [tuple(reversed(range(n))), tuple(range((len(profile) - 1) * n, len(profile) * n))]
    for ring, (radius, z) in enumerate(profile):
        for i in range(n):
            angle = tau * i / n
            r = radius - (0.045 if fluted and ring in (2, 3) and i % 2 else 0)
            vertices.append((r * cos(angle), r * sin(angle), z))
            if ring:
                a = ring * n + i
                b = ring * n + (i + 1) % n
                faces.append((a - n, b - n, b, a))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = not fluted and abs(face.normal.z) < 0.01
    return mesh


def _check_fit(cup, caps, counted, d):
    """Check mesh clearances for a full cup and after counting out the first ten."""
    bpy.context.view_layer.update()
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    # The faces between neighbouring rim vertices bound the usable radius.
    inside = min(face.center.xy.length for face in cup.data.polygons if abs(face.normal.z) < 0.01)
    diameter = caps[0].dimensions.x
    height = caps[0].dimensions.z
    if not isclose(diameter, d["cap_diameter"], abs_tol=1e-5) or not isclose(height, d["cap_height"], abs_tol=1e-5):
        raise ValueError("Check the dimensions of the shared cap mesh")
    for a, b in combinations(caps, 2):
        delta = a.location - b.location
        if abs(delta.z) < height - 1e-5 and delta.xy.length < diameter:
            raise ValueError("Caps overlap")
    contents = caps[: len(caps) - counted]
    for i, cap in enumerate(contents):
        support = floor if i < 7 else contents[i - 7].location.z + height
        if not isclose(cap.location.z, support, abs_tol=1e-5):
            raise ValueError("Each cap needs support from the base or the stack below")
    radial = inside - max((cap.location - cup.location).xy.length for cap in contents) - diameter / 2
    headroom = cup.dimensions.z - max(cap.location.z for cap in contents) - height
    if min(radial, headroom) <= 0:
        raise ValueError("The caps must fit inside the cup")
    rows = {}
    for cap in caps[len(contents) :]:
        distance = (cap.location - cup.location).xy.length
        if cap.location.z != 0 or distance <= (cup.dimensions.x + diameter) / 2:
            raise ValueError("Keep the counted caps on the table clear of the cup")
        rows.setdefault(cap.location.y, set()).add(cap.location.x)
    if counted and (len(rows) != 2 or any(len(row) != 5 for row in rows.values())):
        raise ValueError("One ten needs two rows of five")
    print(f"{len(contents)} in cup, {counted} on table: {radial:.2f} cm to wall, {headroom:.2f} cm to rim")


def assemble() -> None:
    """Pack all 24 caps, then transfer ten to the tabletop for the illustration."""
    d = dimensions()
    r, h, t = d["cup_inside_radius"], d["cup_height"], d["wall"]
    plastic = material("Clear plastic", (0.81, 0.96, 1), (1, 1, 1), 0, 0.12)
    shader = plastic.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.47
    shell = _shell("Cup", [(r + t, 0), (r + t, h), (r, h), (r, t)], plastic)
    cup = bpy.data.objects.new("Clear cup", shell)
    bpy.context.collection.objects.link(cup)
    cup.location = (-9.5, 0, 0)
    radius, height = d["cap_diameter"] / 2, d["cap_height"]
    gold = material("Sunflower plastic", (1, 0.44, 0.012), (24, 24, 24), 0.003, 0.37)
    profile = [
        (radius - t, height - t),
        (radius - t, 0),
        (radius, 0),
        (radius, height - 0.1),
        (radius - 0.045, height - 0.025),
        (radius - 0.12, height),
    ]
    cap_mesh = _shell("Ribbed cap", profile, gold, fluted=True)
    caps = []
    for i in range(24):
        layer, slot = divmod(i, 7)
        angle = slot * tau / 6
        offset = d["stack_pitch"] if slot else 0
        cap = bpy.data.objects.new("Bottle cap", cap_mesh)
        bpy.context.collection.objects.link(cap)
        cap.location = (cup.location.x + offset * cos(angle), offset * sin(angle), t + layer * height)
        caps.append(cap)
    _check_fit(cup, caps, 0, d)
    pitch = d["row_pitch"]
    for i, cap in enumerate(caps[-10:]):
        row, column = divmod(i, 5)
        cap.location = (5.5 + (column - 2) * pitch, (row - 0.5) * pitch - 1.3, 0)
    _check_fit(cup, caps, 10, d)
    teal = material("Teal worktop", (0.018, 0.22, 0.24), (1, 13, 9), 0.008)
    box("Table", (0, 0, -1), (150, 150, 2), teal, 0.1)
    light((-16, -14, 33), (0, 0, 3), 11000, 19)
    light((17, 8, 24), (0, 0, 3), 6000, 16)
