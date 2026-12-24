"""Model a suspended kitchen lid at the moment of a gentle tap.

Purpose: Check the distance above the table, the suspension and the two contact positions in the card.
Scope: Dimensions in centimetres come from the lab's prepared geometry. The cord follows the underside of a round
    grip. A temporary sphere represents the tip of a finger. Neither the adult hand above the frame nor the child's
    grip on the pencil is modelled. This scene does not calculate the response of the metal or predict a sound.
Usage: Run make model damped-bell or make render damped-bell from the project root.
Outputs: Populate the Blender studio with the untouched lid and the pencil resting on the table for the opening illustration.
Failure: Raise ValueError on a bad fit before the studio saves the scene.
Used by: The local model and illustration builds in tools/build.py through tools/studio.py.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _lid(radius, gap, steel):
    """Turn a shallow metal shell with a flat handle seat and a rounded lip."""
    seat = gap + 2.2
    profile = [(0.01, seat), (3.8, seat), (5, seat - 0.05), (7, seat - 0.4), (radius - 0.6, gap + 0.4)]
    steps = 128
    vertices = [(r * cos(2 * pi * i / steps), r * sin(2 * pi * i / steps), z) for r, z in profile for i in range(steps)]
    faces = [list(range(steps))]
    for i in range(len(vertices) - steps):
        j = i + 1 if (i + 1) % steps else i + 1 - steps
        faces.append([i, i + steps, j + steps, j])
    mesh = bpy.data.meshes.new("Spun steel")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    lid = bpy.data.objects.new("Lid", mesh)
    bpy.context.collection.objects.link(lid)
    lid.data.materials.append(steel)
    for face in mesh.polygons:
        face.use_smooth = True
    shell = lid.modifiers.new("Sheet metal", "SOLIDIFY")
    shell.thickness = 0.07
    bpy.ops.mesh.primitive_torus_add(
        major_segments=128,
        minor_segments=32,
        major_radius=radius - 0.32,
        minor_radius=0.32,
        location=(0, 0, gap + 0.32),
    )
    rim = bpy.context.object
    rim.name = "Rolled edge"
    rim.data.materials.append(steel)
    bpy.ops.object.shade_smooth()
    return lid, rim


def _suspension(d, seat):
    """Pass the doubled cord under the grip, leaving both ends free for the adult."""
    width, radius, height = d["handle_width"], d["handle_radius"], d["handle_height"]
    grip = material("Teal handle", (0.008, 0.21, 0.2), (8, 8, 8), 0.008, 0.38)
    feet = [box("Post", (side * width / 2, 0, seat + height / 2), (1.2, 1.2, height), grip, 0.2) for side in (-1, 1)]
    axis = seat + height
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, depth=width + 1.36, radius=radius, location=(0, 0, axis), rotation=(0, pi / 2, 0)
    )
    handle = bpy.context.object
    handle.name = "Loop handle"
    handle.data.materials.append(grip)
    bevel = handle.modifiers.new("Soft ends", "BEVEL")
    bevel.width, bevel.segments = 0.2, 6

    cord = bpy.data.curves.new("Suspension", "CURVE")
    cord.dimensions = "3D"
    cord.bevel_depth = d["string_radius"]
    cord.bevel_resolution = 4
    bend = radius + cord.bevel_depth
    length = (d["string_length"] - pi * bend) / 2
    if length <= 0 or height <= bend + cord.bevel_depth or width <= 1.2 + 2 * cord.bevel_depth:
        raise ValueError("The doubled string must clear the lid and pass between the posts")
    path = [(0, -bend * cos(i * pi / 64), axis - bend * sin(i * pi / 64)) for i in range(65)]
    path = [(0, -bend, axis + length), *path, (0, bend, axis + length)]
    spline = cord.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, position in zip(spline.points, path):
        point.co = (*position, 1)
    cord.materials.append(material("Orange cotton", (0.96, 0.16, 0.014), (12, 12, 12), 0.045))
    string = bpy.data.objects.new("String", cord)
    bpy.context.collection.objects.link(string)
    return feet, handle, string


def _pencil(d, x, z):
    """Put the flat wooden end at the rightmost point of the rim."""
    paint = material("Yellow lacquer", (1, 0.51, 0.005), (1, 8, 8), 0.004, 0.35)
    wood = material("Cedar", (0.86, 0.52, 0.22), (1, 14, 14), 0.024)
    lead = material("Graphite", (0.035, 0.05, 0.065), (8, 8, 8), 0.005)
    radius = d["pencil_radius"]
    parts = []
    for length, left, right, finish in (
        (d["pencil_length"] - 1.5, radius, radius, paint),
        (1.2, radius, 0.08, wood),
        (0.3, 0.08, 0.03, lead),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=left,
            radius2=right,
            depth=length,
            location=(x + length / 2, 0, z),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.data.materials.append(finish)
        part.name = finish.name
        parts.append(part)
        x += length
    return parts


def assemble() -> None:
    """Check the free and touched configurations and save the free trial."""
    d = dimensions()
    radius, gap = d["lid_diameter"] / 2, d["table_gap"]
    steel = material("Stainless steel", (0.7, 0.76, 0.83), (15, 15, 15), 0.002, 0.29)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.83
    surface = material("Blue tabletop", (0.043, 0.18, 0.34), (0.5, 6, 8), 0.017)
    table = box("Table", (0, 0, -1), (200, 200, 2), surface, 0.2)
    lid, rim = _lid(radius, gap, steel)
    feet, handle, string = _suspension(d, gap + 2.2)
    pencil = _pencil(d, radius, rim.location.z)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=d["finger_radius"], location=(-radius - d["finger_radius"], 0, rim.location.z)
    )
    finger = bpy.context.object
    graph = bpy.context.evaluated_depsgraph_get()

    def extent(obj, axis):
        """Measure the evaluated world-space mesh, including bevels and the cord surface."""
        evaluated = obj.evaluated_get(graph)
        mesh = evaluated.to_mesh()
        values = [(evaluated.matrix_world @ vertex.co)[axis] for vertex in mesh.vertices]
        evaluated.to_mesh_clear()
        return min(values), max(values)

    def check(label, actual, expected):
        """Allow for single precision and the polygonal approximation of the cord bend."""
        if not isclose(actual, expected, abs_tol=0.0005):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    left, right = extent(rim, 0)
    bottom, top = extent(rim, 2)
    check("Lid diameter", right - left, d["lid_diameter"])
    check("Clearance", bottom - extent(table, 2)[1], gap)
    if gap <= 0 or extent(pencil[0], 2)[0] <= 0 or extent(finger, 2)[0] <= 0:
        raise ValueError("Keep the pencil, finger and lid above the table")
    for foot in feet:
        check("Post seated on lid", extent(foot, 2)[0], extent(lid, 2)[1])
    check("String around handle", extent(string, 2)[0] + 2 * d["string_radius"], extent(handle, 2)[0])
    measured = string.data.splines[0].calc_length()
    check("String length", measured, d["string_length"])
    check("Pencil length", extent(pencil[-1], 0)[1] - extent(pencil[0], 0)[0], d["pencil_length"])
    check("Pencil on right", extent(pencil[0], 0)[0], right)
    check("Finger on left", extent(finger, 0)[1], left)
    for contact in (pencil[0], finger):
        check("Contact height", sum(extent(contact, 2)) / 2, (bottom + top) / 2)
        check("Contact in centre plane", sum(extent(contact, 1)) / 2, 0)
    bpy.data.objects.remove(finger, do_unlink=True)
    # Nothing holds the pencil in the opening picture, so it lies on the table in front of the free lid.
    for part in pencil:
        part.location.x += d["pencil_rest"][0]
        part.location.y = d["pencil_rest"][1]
        part.location.z = d["pencil_radius"] * cos(pi / 6)
    print(
        f"Bell fit: {right - left:g} cm lid, {gap:g} cm gap, {measured:.3f} cm cord, contacts at x={left:g}, {right:g} cm"
    )
    for pos, power, size in [((-16, -24, 34), 12500, 21), ((15, 16, 30), 15500, 16)]:
        light(pos, rim.location, power, size)
