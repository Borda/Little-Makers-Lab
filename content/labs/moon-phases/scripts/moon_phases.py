"""Model a white ball resting on a cardboard tube in the light of a desk lamp.

Purpose: Check the seat of the ball and the observer's viewing geometry for each drawing.
Scope: Read centimetres from out/geometry.json and place the observer at ball height on the near
    edge of the table. The line to the lamp represents its centre, not the spread of light from
    the diffuser. This is a tabletop analogy, not a scale model of the Moon's orbit.
Usage: Run make model moon-phases or make render moon-phases at the repository root.
Outputs: Add the first trial to the shared studio and print the measurements for all positions.
Failure: Raise ValueError on an unsupported ball, incorrect contact or reversed phase order.
Used by: tools/studio.py in the isolated lab directory prepared by tools/build.py.
"""

from math import cos, degrees, dist, isclose, radians, sin, sqrt, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _lamp(base):
    """Aim a shaded desk lamp across the table, with a warm source just outside the diffuser."""
    x, y = base
    paint = material("Turquoise enamel", (0.012, 0.39, 0.44), (8, 8, 8), 0.004, 0.25)
    trim = material("Copper trim", (0.94, 0.36, 0.036), (14, 14, 14), 0.008, 0.34)
    dark = material("Blue rubber", (0.01, 0.024, 0.053), (11, 11, 11), 0.01)
    glass = material("Frosted lens", (1, 0.95, 0.83), (1, 1, 1), 0)
    shader = glass.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Emission Color"].default_value = (1, 0.83, 0.51, 1)
    shader.inputs["Emission Strength"].default_value = 4

    def part(name, start, end, r1, r2, finish):
        """Join two centres along the housing axis with a rounded frustum."""
        line = end - start
        bpy.ops.mesh.primitive_cone_add(
            vertices=96, radius1=r1, radius2=r2, depth=line.length, location=(start + end) / 2
        )
        obj = bpy.context.object
        obj.name = name
        obj.rotation_euler = line.to_track_quat("Z", "Y").to_euler()
        obj.data.materials.append(finish)
        bevel = obj.modifiers.new("Soft edge", "BEVEL")
        bevel.width = min(0.13, line.length / 4)
        bevel.segments = 4

    foot = Vector((x, y, 0))
    up = Vector((0, 0, 1))
    pivot = foot + up * 23
    part("Rubber foot", foot, foot + up * 0.4, 7.5, 7.5, dark)
    part("Base", foot + up * 0.4, foot + up * 1.7, 7.5, 6.8, paint)
    part("Stem", foot + up * 1.7, pivot, 0.9, 0.9, paint)
    part("Collar", foot + up * 1.7, foot + up * 3, 1.35, 1.35, trim)
    switch = foot + Vector((1, -4.7, 1.7))
    part("Switch", switch, switch + up * 0.45, 0.9, 0.9, trim)
    axis = Vector((1, 0.32, -0.13)).normalized()
    rim = pivot + 10 * axis
    part("Socket", pivot - 2 * axis, pivot + 3 * axis, 3, 3, dark)
    part("Shade", pivot + 3 * axis, rim, 3, 6.6, paint)
    part("Shade rim", rim - 0.55 * axis, rim, 6.75, 6.75, trim)
    part("Diffuser", rim, rim + 0.08 * axis, 6.25, 6.25, glass)
    light(rim + 0.1 * axis, rim + axis, 32000, 8)
    source = bpy.context.object
    source.data.shape = "DISK"
    source.data.color = (1, 0.82, 0.57)
    return source


def _tube(bore, wall, height):
    """Make an open tube with an inner rim to support the sphere."""
    count = 128
    radius = bore / 2
    rings = [(radius, height), (radius + wall, height), (radius + wall, 0), (radius, 0)]
    vertices = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in rings for i in range(count)]
    faces = []
    for ring in range(4):
        a, b = ring * count, (ring + 1) % 4 * count
        for i in range(count):
            j = (i + 1) % count
            faces.append((a + i, b + i, b + j, a + j))
    mesh = bpy.data.meshes.new("Cardboard tube")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tube = bpy.data.objects.new("Moon stand", mesh)
    bpy.context.collection.objects.link(tube)
    mesh.materials.append(material("Kraft card", (0.58, 0.31, 0.12), (13, 13, 10), 0.035))
    return tube


def assemble() -> None:
    """Check the three views and the intermediate challenge, then show the first position."""
    d = dimensions()
    r = d["ball_diameter"] / 2
    if not 0 < d["bore"] < 2 * r or min(d["wall"], d["tube_height"], d["reach"]) <= 0:
        raise ValueError("The tube must have a smaller opening than the ball")
    height = d["tube_height"] + sqrt(r**2 - (d["bore"] / 2) ** 2)
    eye = Vector((0, 0, height))
    lamp = _lamp(d["lamp_base"])
    tube = _tube(d["bore"], d["wall"], d["tube_height"])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=96, radius=r)
    ball = bpy.context.object
    ball.name = "White Moon"
    ball.data.materials.append(material("White foam", (0.88, 0.9, 0.93), (9, 9, 9), 0.02, 0.92))
    bpy.ops.object.shade_smooth()
    angles = {}
    for angle in (-22.5, 0, 45, -45):
        tube.location = Vector((sin(radians(angle)), cos(radians(angle)), 0)) * d["reach"]
        ball.location = eye + tube.location
        bpy.context.view_layer.update()
        rim = [tube.matrix_world @ v.co for v in tube.data.vertices if v.co.z > 0]
        centre = ball.matrix_world.translation
        diameter = ball.dimensions.x
        # The nearest rim vertices must touch the sphere and no part of the rim may enter it.
        contact = min(dist(centre, point) for point in rim)
        if not (isclose(diameter, 2 * r, abs_tol=0.001) and isclose(contact, diameter / 2, abs_tol=0.001)):
            raise ValueError("Rest the ball on the rim")
        if not isclose(dist(eye, centre), d["reach"], abs_tol=0.001) or centre.y <= r:
            raise ValueError("Keep the ball over the table at a constant distance from the observer")
        angles[angle] = degrees((eye - centre).angle(lamp.location - centre))
        print(
            f"Position {angle:g}°, ball {diameter:.2f} cm, rim to centre {contact:.2f} cm, phase angle {angles[angle]:.1f}°"
        )
    if not angles[-45] > angles[-22.5] > 90 > angles[0] > angles[45] > 0:
        raise ValueError("The three positions must show progressively more of the lit side")
    desk = material("Midnight blue desk", (0.09, 0.19, 0.34), (0.2, 6, 8), 0.02)
    box("Table", (-15, 47, -1), (156, 94, 2), desk, 0.4)
    box("Backdrop", (0, 96, 40), (700, 4, 240), desk, 0)
    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.055
    # A narrow beam shows the lamp and misses the ball, so only the lamp itself lights the Moon.
    light((-72, -15, 51), (-64, 10, 12), 6000, 12)
    bpy.context.object.data.spread = radians(45)
    light((-21, 43, 33), (-25, 25, 11), 15, 20)
