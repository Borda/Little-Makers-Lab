"""Show a child's marked ball turning in place under a steady torch.

Purpose: Check the seat of the ball in a plastic cup and the path of a town on its widest circle.
Scope: Read the prepared centimetre dimensions and turn fractions from out/geometry.json. The light
    illustrates a possible appearance in a dim room. No photometry or human visibility is inferred.
Usage: Run make model day-and-night or make render day-and-night from the project root.
Outputs: Populate the Blender studio with the starting view and print measurements at each stop.
Failure: Raise ValueError if the cup cannot support the sphere or the town misses its target.
Used by: tools/studio.py in the isolated lab directory prepared by tools/build.py.
"""

from math import cos, dist, isclose, pi, radians, sin, sqrt, tau

import bpy
from studio import box, dimensions, light, material


def _cup(height, opening, wall):
    """Revolve a tapered, hollow cup with a flat rim and a solid base."""
    blue = material("Ocean blue cup", (0.008, 0.37, 0.53), (12, 12, 12), 0.005, 0.28)
    foot = opening * 0.8
    profile = [(foot + wall, 0), (opening + wall, height), (opening, height), (foot, wall)]
    vertices = []
    faces = []
    count = 128
    for i in range(count):
        theta = tau * i / count
        vertices.extend((r * cos(theta), r * sin(theta), z) for r, z in profile)
        a, b = 4 * i, 4 * ((i + 1) % count)
        faces.extend((a + j, b + j, b + j + 1, a + j + 1) for j in range(3))
    faces.append(tuple(reversed(range(0, 4 * count, 4))))
    faces.append(tuple(range(3, 4 * count, 4)))
    mesh = bpy.data.meshes.new("Cup wall")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(blue)
    return cup


def _torch(d, height, ink):
    """Place a short handheld torch with its beam centred on the ball."""
    amber = material("Orange shell", (1, 0.21, 0.015), (16, 16, 16), 0.01, 0.35)
    lens = material("Warm lens", (1, 0.95, 0.65), (1, 1, 1), 0)
    front = -d["diameter"] / 2 - d["lens_gap"]
    radius, length = d["torch_radius"], d["torch_length"]

    def barrel(name, offset, depth, width, finish):
        """Measure each band of the torch back from the front lens."""
        centre = (front - offset - depth / 2, 0, height)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=width, depth=depth, location=centre, rotation=(0, pi / 2, 0)
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(finish)
        bevel = obj.modifiers.new("Rounded edge", "BEVEL")
        bevel.width = min(0.08, depth / 4)
        bevel.segments = 3
        return obj

    glass = barrel("Lens", 0, 0.1, radius * 0.85, lens)
    barrel("Rim", 0.1, 0.45, radius, ink)
    barrel("Head", 0.55, 2.45, radius, amber)
    barrel("Grip", 3, length - 3.6, radius * 0.78, ink)
    barrel("End cap", length - 0.6, 0.6, radius * 0.85, amber)
    for i in range(5):
        barrel("Grip ring", 5.7 + 0.65 * i, 0.18, radius * 0.81, amber)
    box("Switch", (front - 4.25, 0, height + 0.77 * radius), (1.45, 0.9, 0.38), amber, 0.16)
    bpy.ops.object.light_add(type="SPOT", location=(front + 0.01, 0, height), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object.data
    lamp.energy = 13000
    lamp.color = (1, 0.8, 0.48)
    lamp.spot_size = radians(64)
    lamp.spot_blend = 0.5
    lamp.shadow_soft_size = 0.08
    return glass


def assemble() -> None:
    """Check mesh contact and the town's position before and after each half turn."""
    d = dimensions()
    radius, opening = d["diameter"] / 2, d["cup_opening"] / 2
    if not 0 < opening < radius or d["diameter"] != 12 or d["turns"] != [0, 0.5, 1]:
        raise ValueError("Check the cup opening, ball diameter and turn sequence against the card")
    height = d["cup_height"] + sqrt(radius**2 - opening**2)
    cup = _cup(d["cup_height"], opening, d["wall"])
    ink = material("Midnight ink", (0.004, 0.012, 0.026), (8, 8, 8), 0.01)
    tape = material("Yellow masking tape", (1, 0.57, 0.006), (9, 9, 9), 0.012)
    foam = material("Pale foam", (0.72, 0.87, 0.96), (12, 12, 12), 0.022)
    glass = _torch(d, height, ink)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256, ring_count=128, radius=radius, location=(0, 0, height))
    ball = bpy.context.object
    ball.name = "Ball with taped town"
    for finish in (foam, tape, ink):
        ball.data.materials.append(finish)
    # Colour the surface itself so the marker stays flush at every turn.
    for face in ball.data.polygons:
        face.use_smooth = True
        x, y, z = face.center
        if x < 0 and abs(y) < 1.65 and abs(z) < 1.05:
            face.material_index = 2 if y**2 + z**2 < 0.60**2 else 1
    bpy.context.view_layer.update()
    surface = [ball.matrix_world @ v.co for v in ball.data.vertices]
    bottom = min(v.z for v in surface)
    measured = (max(v.z for v in surface) - bottom) / 2
    rim = [cup.matrix_world @ v.co for v in list(cup.data.vertices)[2::4]]
    if bottom <= d["wall"] or any(not isclose(dist(v, ball.location), measured, abs_tol=1e-5) for v in rim):
        raise ValueError("Ball must rest on the inner rim above the cup floor")
    lens = max((glass.matrix_world @ v.co).x for v in glass.data.vertices)
    gap = min(v.x for v in surface) - lens
    if gap <= 0 or not isclose(gap, d["lens_gap"], abs_tol=1e-5):
        raise ValueError(f"Torch gap {gap} cm differs from the intended lens clearance")
    dots = [face.center for face in ball.data.polygons if face.material_index == 2]
    town = sum(dots[1:], dots[0]) / len(dots)
    print(f"Ball diameter {2 * measured:.2f} cm, cup insertion {rim[0].z - bottom:.2f} cm, lens gap {gap:.2f} cm")
    for turn, direction in zip(d["turns"], (-1, 1, -1), strict=True):
        ball.rotation_euler.z = tau * turn
        bpy.context.view_layer.update()
        position = ball.matrix_world @ town
        # The centroid of a curved dot lies slightly inside the sphere.
        if dist(position, (direction * measured, 0, height)) > 0.03:
            raise ValueError(f"Town off course after {turn} turns")
        print(f"Turns {turn:g}, town x {position.x:.2f} cm, height {position.z:.2f} cm")
    desk = material("Indigo desk", (0.035, 0.048, 0.13), (0.3, 5, 5), 0.02)
    box("Table", (0, 0, -1), (200, 200, 2), desk, 0)
    light((-30, -15, 30), (0, 0, 8), 1700, 22)
    light((10, 20, 25), (0, 0, 8), 700, 12)
