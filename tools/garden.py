"""Place the outdoor activities in a sunlit garden.

Purpose: Give the paper models a level picnic table and show where the marked walking lanes meet the grass.
Scope: Make repeatable foliage, lawn, timber and light with native Blender meshes. Keep the existing model
    coordinates, camera and support heights. The walking exercise uses a miniature garden at the lane scale.
Usage: In a Blender assembly call picnic_table with the top elevation and rear edge, or garden_path with
    the dimensions of the paved strip and the scale denominator.
Outputs: Add scenery and sunlight to the active scene without writing external assets.
Failure: Blender mesh and material errors propagate to the model build.
Used by: Outdoor skills lab models run through tools/studio.py.
"""

from math import cos, sin, tau
from random import Random

import bpy
from mathutils import Vector
from studio import box, material


def _foliage(name, vertices, faces, palette, rng):
    """Batch the blades or folded leaves in one mesh with several sunlit greens."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for color in palette:
        mesh.materials.append(material(name, color, (3, 5, 5), 0.006))
    mesh.polygons.foreach_set("material_index", [rng.randrange(len(palette)) for _ in faces])


def _tree(x, y, ground, scale, rng):
    """Raise a forked sapling with tapering limbs and sprays of creased leaves."""
    bark = material("Ridged bark", (0.16, 0.073, 0.032), (1.7, 1.7, 0.14), 0.55)
    branches = bpy.data.curves.new("Apple tree", "CURVE")
    branches.dimensions = "3D"
    branches.bevel_depth = 1
    branches.bevel_resolution = 3
    branches.use_fill_caps = True
    tree = bpy.data.objects.new("Apple tree", branches)
    bpy.context.collection.objects.link(tree)
    branches.materials.append(bark)
    tree.location = (x, y, ground)
    tree.scale = (scale,) * 3

    def branch(points):
        """Share fork points between the main stem and smaller offshoots."""
        spline = branches.splines.new("POLY")
        spline.points.add(len(points) - 1)
        for point, (center, radius) in zip(spline.points, points):
            point.co = (*center, 1)
            point.radius = radius

    fork = Vector((3, -1, 49))
    branch([((0, 0, -2), 8), ((-1, 0, 8), 5), ((1, 1, 32), 4.1), (fork, 3.7)])
    vertices, faces = [], []
    for arm in range(7):
        angle = arm * 2.4
        reach = Vector((cos(angle), sin(angle), 0))
        elbow = fork + reach * rng.uniform(14, 25) + Vector((0, 0, rng.uniform(10, 48)))
        tip = elbow + reach * 15 + Vector((0, 0, rng.uniform(12, 38)))
        branch([(fork, 2.1), (elbow, 1.35), (tip, 0.45)])
        for k in range(12):
            base = elbow.lerp(tip, k / 12)
            theta = angle + rng.uniform(-1.6, 1.6)
            shoot = Vector((cos(theta), sin(theta), rng.uniform(-0.3, 1.1))) * rng.uniform(11, 24)
            branch([(base, 0.32), (base + shoot, 0.075)])
            for j in range(12):
                start = base + shoot * ((j + 1) / 12)
                az = theta + (-1) ** j * rng.uniform(0.45, 1.6)
                axis = Vector((cos(az), sin(az), rng.uniform(-0.57, 0.65))) * rng.uniform(4.5, 8.5)
                side = Vector((-sin(az), cos(az), rng.uniform(-0.5, 0.5))) * 1.55
                # Two shoulders on each side round the blade between its stalk and its tip.
                low, high = start + axis * 0.3, start + axis * 0.66
                ridge = start + axis * 0.48 + Vector((0, 0, 0.45))
                outline = (start, low + side * 0.92, high + side * 0.84, start + axis, high - side * 0.84)
                n = len(vertices)
                vertices.extend(tree.location + scale * p for p in (*outline, low - side * 0.92, ridge))
                faces.extend([(n, n + 1, n + 2, n + 3, n + 6), (n, n + 6, n + 3, n + 4, n + 5)])
    _foliage("Apple leaves", vertices, faces, [(0.064, 0.20, 0.018), (0.15, 0.33, 0.025), (0.084, 0.26, 0.043)], rng)


def _lawn(ground, width, near, far, scale, rng):
    """Scatter leaning tufts over the soil beyond one edge of the work surface."""
    turf = material("Mown lawn", (0.089, 0.19, 0.026), (0.8 / scale, 0.8 / scale, 1), 0.5 * scale)
    box("Turf", (0, (near + far) / 2, ground - scale), (width, far - near, 2 * scale), turf, 0)
    vertices, faces = [], []
    # Concentrate fine geometry in the strip visible over the rear edge of the tabletop.
    left, right = (-95, 34) if scale == 1 else (-width / 2, width / 2)
    # The added strip draws its own numbers, so the trees after it keep their established shape and shade.
    beyond = Random(5)
    tufts = [(rng, left, right)] * (30000 if scale == 1 else 12000)
    if scale == 1:
        tufts += [(beyond, right, 150)] * 27000
    for source, start, end in tufts:
        x, y = source.uniform(start, end), source.uniform(25, 255) if scale == 1 else source.uniform(near, far)
        for _ in range(4):
            angle = source.random() * tau
            dx, dy = scale * cos(angle), scale * sin(angle)
            n = len(vertices)
            vertices.extend(
                [
                    (x - 0.18 * dy, y + 0.18 * dx, ground),
                    (x + 0.18 * dy, y - 0.18 * dx, ground),
                    (x + 2 * dx, y + 2 * dy, ground + source.uniform(1.4, 4.3) * scale),
                ]
            )
            faces.append((n, n + 1, n + 2))
    _foliage("Grass", vertices, faces, [(0.17, 0.34, 0.046), (0.31, 0.43, 0.076), (0.064, 0.23, 0.032)], rng)


def _sun():
    """Let the canopy cast soft-edged shadows across the work in cool skylight."""
    bpy.ops.object.light_add(type="SUN", location=(-115, -45, 100))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.8
    sun.data.angle = 0.052
    sun.data.color = (1, 0.89, 0.72)
    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.78


def picnic_table(height: float, rear: float, *, cool: bool = False) -> None:
    """Keep broad, flush boards under the whole assembly, leaving lawn visible behind it."""
    rng = Random(round(100 * rear))
    tint = (0.18, 0.32, 0.35) if cool else (0.52, 0.32, 0.16)
    for i in range(6):
        shade = rng.uniform(0.86, 1.08)
        finish = material("Weathered ash", tuple(c * shade for c in tint), (0.19, 7, 8), 0.027)
        box("Picnic plank", (0, rear - 6 - 12 * i, height - 1.6), (146, 12, 3.2), finish, 0.085)
    for x in (-57, 57):
        for y in (rear - 8, rear - 64):
            box("Table leg", (x, y, height - 35.6), (6, 6, 64.8), finish, 0.18)
    _lawn(height - 68, 320, -90, 275, 1, rng)
    _tree(-16, 135, height - 68, 1, rng)
    # Keep the near canopy outside the camera rays even for the widest tray.
    _tree(-140, -48, height - 68, 1.45, rng)
    _sun()


def garden_path(size: list[float], denominator: float) -> None:
    """Continue the flat paving past the marks and flank the lanes with grass and trees."""
    rng = Random(87)
    width, depth, height = size
    scale = 1 / denominator
    paving = material("Path extension", (0.085, 0.115, 0.14), (9, 9, 14), 0.035)
    for side in (-1, 1):
        box("Path extension", (side * (width / 2 + 5), 0, height / 2), (10, depth, height), paving, 0.06)
        near, far = sorted((side * depth / 2, side * (depth / 2 + 9)))
        _lawn(height - 0.08, width + 20, near, far, scale, rng)
        _tree(side * 14, side * (depth / 2 + 4), height - 0.08, scale, rng)
    _sun()
