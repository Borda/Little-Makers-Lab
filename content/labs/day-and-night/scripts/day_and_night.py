"""Show a child's marked ball turning in place under a steady torch.

Purpose: Check the seat of the ball in a plastic cup, the torch on its books and the path of a town on its widest circle.
Scope: Read the prepared centimetre dimensions and turn fractions from out/geometry.json. The light
    illustrates a possible appearance in a dim room. No photometry or human visibility is inferred.
Usage: Run make model day-and-night or make render day-and-night from the project root.
Outputs: Populate the Blender studio with the starting view and print measurements at each stop.
Failure: Raise ValueError if the cup cannot support the sphere or the town misses its target.
Used by: tools/studio.py in the isolated lab directory prepared by tools/build.py.
"""

from math import acos, atan2, cos, dist, isclose, pi, radians, sin, sqrt, tau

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
    """Rest the torch body on the books with its wide head beyond their edge."""
    amber = material("Orange shell", (1, 0.21, 0.015), (16, 16, 16), 0.01, 0.35)
    teal = material("Teal head", (0.02, 0.42, 0.37), (16, 16, 16), 0.01, 0.35)
    lens = material("Warm lens", (1, 0.95, 0.65), (1, 1, 1), 0)
    front = -d["diameter"] / 2 - d["lens_gap"]
    radius, grip, length = d["torch_radius"], d["grip_radius"], d["torch_length"]

    def barrel(name, offset, depth, near, far, finish):
        """Measure each part of the torch back from the front lens."""
        centre = (front - offset - depth / 2, 0, height)
        bpy.ops.mesh.primitive_cone_add(
            vertices=96, radius1=far, radius2=near, depth=depth, location=centre, rotation=(0, pi / 2, 0)
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(finish)
        bevel = obj.modifiers.new("Rounded edge", "BEVEL")
        bevel.width = min(0.08, depth / 4)
        bevel.segments = 3
        return obj

    glass = barrel("Lens", 0, 0.1, radius * 0.85, radius * 0.85, lens)
    barrel("Rim", 0.1, 1.6, radius, radius, teal)
    barrel("Head", 1.7, 2.6, radius, grip, teal)
    body = barrel("Body", 4.3, length - 4.3, grip, grip, amber)
    box("Switch", (front - 5.7, 0, height + grip), (1.4, 0.9, 0.38), ink, 0.16)
    bpy.ops.object.light_add(type="SPOT", location=(front + 0.01, 0, height), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object.data
    lamp.energy = 30000
    lamp.color = (1, 0.8, 0.48)
    lamp.spot_size = radians(64)
    lamp.spot_blend = 0.5
    lamp.shadow_soft_size = 0.08
    return glass, body


def _books(d, front):
    """Pile two books behind the torch head and return the height of the pile."""
    depth, width, top = d["books"]
    paper = material("Book pages", (0.9, 0.82, 0.66), (6, 6, 6), 0.01)
    colours = ((0.05, 0.3, 0.65), (0.03, 0.45, 0.38))
    centre = front - 4.8 - depth / 2
    each = top / len(colours)
    for i, colour in enumerate(colours):
        cover = material(f"Book cover {i + 1}", colour, (8, 8, 8), 0.005)
        for z in (0.2, each - 0.2):
            box("Book cover", (centre, 0, i * each + z), (depth, width, 0.4), cover, 0.08)
        box("Spine", (centre - depth / 2 + 0.2, 0, (i + 0.5) * each), (0.4, width, each), cover, 0.08)
        box("Pages", (centre + 0.1, 0, (i + 0.5) * each), (depth - 0.6, width - 0.6, each - 0.8), paper, 0)
    return top


def _strap(d, front, height, tape):
    """Run a strip of tape over the torch body and down to the top book on both sides."""
    radius, reach, drop = d["grip_radius"] + 0.03, 4.0, d["grip_radius"] - 0.02
    away = sqrt(reach**2 + drop**2)
    # The free strip leaves the body along the tangent.
    rise = acos(radius / away) - atan2(drop, reach)
    arc = [rise + (pi - 2 * rise) * i / 32 for i in range(33)]
    path = [(reach + 1, -drop), (reach, -drop)]
    path += [(radius * cos(a), radius * sin(a)) for a in arc]
    path += [(-reach, -drop), (-reach - 1, -drop)]
    x = front - 8.2
    vertices = [(x + side, y, height + z) for y, z in path for side in (-0.8, 0.8)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(path) - 1)]
    mesh = bpy.data.meshes.new("Torch tape")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strap = bpy.data.objects.new("Torch tape", mesh)
    bpy.context.collection.objects.link(strap)
    strap.data.materials.append(tape)


def assemble() -> None:
    """Check mesh contact and the town's position at the start and at each stop."""
    d = dimensions()
    radius, opening = d["diameter"] / 2, d["cup_opening"] / 2
    if not 0 < opening < radius or d["diameter"] != 12 or d["turns"] != [0, 0.25, 0.5, 1]:
        raise ValueError("Check the cup opening, ball diameter and turn sequence against the card")
    height = d["cup_height"] + sqrt(radius**2 - opening**2)
    cup = _cup(d["cup_height"], opening, d["wall"])
    ink = material("Midnight ink", (0.004, 0.012, 0.026), (8, 8, 8), 0.01)
    tape = material("Yellow masking tape", (1, 0.57, 0.006), (9, 9, 9), 0.012)
    foam = material("Pale foam", (0.72, 0.87, 0.96), (12, 12, 12), 0.022)
    glass, body = _torch(d, height, ink)
    front = -radius - d["lens_gap"]
    pile = _books(d, front)
    _strap(d, front, height, tape)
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
    rest = min((body.matrix_world @ v.co).z for v in body.data.vertices) - pile
    if abs(rest) > 0.05:
        raise ValueError(f"Torch body misses the top book by {rest} cm")
    dots = [face.center for face in ball.data.polygons if face.material_index == 2]
    town = sum(dots[1:], dots[0]) / len(dots)
    print(f"Ball diameter {2 * measured:.2f} cm, cup insertion {rim[0].z - bottom:.2f} cm, lens gap {gap:.2f} cm")
    print(f"Torch body rests {rest:.2f} cm above the {pile:g} cm pile of books")
    for turn, (across, near) in zip(d["turns"], ((-1, 0), (0, -1), (1, 0), (-1, 0)), strict=True):
        ball.rotation_euler.z = tau * turn
        bpy.context.view_layer.update()
        position = ball.matrix_world @ town
        # The centroid of a curved dot lies slightly inside the sphere.
        if dist(position, (across * measured, near * measured, height)) > 0.03:
            raise ValueError(f"Town off course after {turn} turns")
        print(f"Turns {turn:g}, town x {position.x:.2f} cm, y {position.y:.2f} cm, height {position.z:.2f} cm")
    desk = material("Dim wooden desk", (0.5, 0.32, 0.17), (0.3, 5, 5), 0.02)
    box("Table", (0, 0, -1), (200, 200, 2), desk, 0)
    light((-30, -15, 30), (0, 0, 8), 1300, 22)
    light((10, 20, 25), (0, 0, 8), 500, 12)
