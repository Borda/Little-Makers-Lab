"""Model a covered fridge magnet, six strips of card and a steel clip ready for the lift test.

Purpose: Show how the clip lies across the card so that both ends of the strip remain free to hold.
Scope: Read centimetres from the isolated lab's out/geometry.json and measure the meshes at contact for each
    layer count. Attraction, flexibility and whether a particular magnet can lift the clip are outside this model.
Usage: Run make model magnet-layers or make render magnet-layers at the repository root.
Outputs: Populate the studio scene and report the contact gaps. Lay every part on
    the table before the test so the reader can see the clip without revealing a trial result.
Failure: Reject invalid sizes or misaligned parts before the studio saves the scene.
Used by: The shared Blender studio for chapter previews and the illustrated lab card.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _paper_clip(d):
    """Bend one continuous wire into three nested turns with clearance between the legs."""
    wire = d["wire_diameter"]
    radius = (d["clip_width"] - wire) / 2
    end = (d["clip_length"] - wire) / 2
    pitch = 1.6 * wire
    if radius <= 2 * pitch or end <= 2 * radius:
        raise ValueError("The clip needs clearance between the wire turns")
    path = [(radius, -end + 2 * radius)]
    for x, y, r, start in [
        (0, end - radius, radius, 0),
        (-pitch / 2, -end + radius - pitch / 2, radius - pitch / 2, pi),
        (0, end - radius - pitch, radius - pitch, 0),
    ]:
        for i in range(33):
            angle = start + i * pi / 32
            path.append((x + r * cos(angle), y + r * sin(angle)))
    path.append((-radius + pitch, -end + 2 * radius))
    curve = bpy.data.curves.new("Bent wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire / 2
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    line = curve.splines.new("POLY")
    line.points.add(len(path) - 1)
    for point, (x, y) in zip(line.points, path):
        point.co = (x, y, wire / 2, 1)
    steel = material("Polished steel", (0.54, 0.6, 0.65), (18, 18, 18), 0.001, 0.22)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.88
    curve.materials.append(steel)
    clip = bpy.data.objects.new("Steel paper clip", curve)
    bpy.context.collection.objects.link(clip)
    return clip


def _check_fit(d, clip, strips, base, case):
    """Check contact and centring on the evaluated geometry before each attempted lift."""
    graph = bpy.context.evaluated_depsgraph_get()

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.0001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    def measure(obj, width, depth, height, bottom):
        """Check each part against the common centre and return its measured upper surface."""
        mesh = obj.evaluated_get(graph)
        if obj.type == "CURVE":
            # The curve box includes the spline radius instead of the bevelled wire.
            corners = [mesh.matrix_world @ vertex.co for vertex in mesh.to_mesh().vertices]
            mesh.to_mesh_clear()
        else:
            corners = [mesh.matrix_world @ Vector(v) for v in mesh.bound_box]
        x, y, z = zip(*corners)
        for axis, span in [(x, width), (y, depth), (z, height)]:
            check(obj.name, max(axis) - min(axis), span)
        for axis in (x, y):
            check(obj.name, max(axis) + min(axis), 0)
        check(obj.name, min(z), bottom)
        return max(z)

    top = measure(clip, d["clip_width"], d["clip_length"], d["wire_diameter"], 0)
    z = top
    for strip in strips:
        z = measure(strip, d["strip_length"], d["strip_width"], d["thickness"], z)
    diameter = d["magnet_diameter"]
    seam = measure(base, diameter, diameter, d["base_height"], z)
    measure(case, diameter, diameter, d["case_height"], seam)
    gap = seam - d["base_height"] - top
    check("Separation", gap, len(strips) * d["thickness"])
    print(f"Checked {len(strips)} layers, clip to case {abs(gap):.2f} cm")


def assemble() -> None:
    """Check every stack from no strip to all six, then lay the parts out on a blue wooden table."""
    d = dimensions()
    if min(d.values()) <= 0 or not d["magnet_diameter"] <= d["strip_width"] < d["clip_length"] < d["strip_length"]:
        raise ValueError("Card must cover the magnet, show the clip ends and leave room for fingers")
    clip = _paper_clip(d)
    card = material("Tea carton", (0.72, 0.4, 0.15), (22, 22, 22), 0.012)
    red = material("Cherry red plastic", (0.76, 0.027, 0.022), (28, 28, 28), 0.001, 0.24)
    grey = material("Sealed underside", (0.035, 0.052, 0.075), (24, 24, 24), 0.004)
    parts = []
    for name, height, finish in [("Base", d["base_height"], grey), ("Cap", d["case_height"], red)]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=d["magnet_diameter"] / 2, depth=height)
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(finish)
        bevel = obj.modifiers.new("Radius", "BEVEL")
        bevel.width = height * 0.16
        bevel.segments = 8
        parts.append(obj)
    base, case = parts
    strips = []
    for count in range(int(d["strips"]) + 1):
        z = d["wire_diameter"] + count * d["thickness"]
        if count:
            size = (d["strip_length"], d["strip_width"], d["thickness"])
            strips.append(box("Card", (0, 0, z - d["thickness"] / 2), size, card, 0.012))
        base.location.z = z + d["base_height"] / 2
        case.location.z = z + d["base_height"] + d["case_height"] / 2
        _check_fit(d, clip, strips, base, case)
    spare = d["thickness"] * (len(strips) - 1)
    for part in parts:
        part.location.z -= d["wire_diameter"] + spare
    for strip in strips:
        strip.location.z -= d["wire_diameter"]
    for strip in strips[1:]:
        strip.location += Vector((5, 4.6, -d["thickness"]))
    clip.location = (6.5, -2.2, 0)
    clip.rotation_euler.z = pi / 2
    wood = material("Blue stained wood", (0.16, 0.42, 0.59), (0.42, 7, 5), 0.014)
    box("Table", (0, 0, -1), (100, 100, 2), wood, 0.04)
    light((-5, -6, 11), (0, 0, 1), 1150, 7)
    light((7, 3, 5), (0, 0, 1), 520, 6)
