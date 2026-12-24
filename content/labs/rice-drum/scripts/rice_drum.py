"""Build a film-covered bowl and check the resting rice and tap positions.

Purpose: Model a quiet tabletop drum before either fingertip tap.
Scope: Dimensions are in centimetres. The bowl has a flat lip and a hollow interior. A single membrane spans
    the lip and gathers down the sides. The five dry grains are ellipsoids. A flat ink
    dot marks the inner tap spot. There is no impact or sound simulation.
Usage: Run make model rice-drum or make render rice-drum from the repository root.
Outputs: Add checked meshes, materials, lights and a table to the shared studio scene and print fit measurements.
Failure: Raise ValueError before export when coverage, contact or the free tapping area fails a dimensional check.
Used by: tools/studio.py in Blender through the lab build and rendering commands.
"""

from itertools import combinations
from math import cos, hypot, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _surface(name, rings, finish, *, bowl=False):
    """Join circular sections and close the bowl base or the flat top of the film."""
    count = 192
    vertices = []
    faces = []
    for radius, height in rings:
        for index in range(count):
            angle = tau * index / count
            # Gather the surplus at the corners below the rim, leaving the drum head smooth.
            r, z = radius, height
            if not bowl and height < rings[0][1]:
                r += 0.025 + 0.055 * (1 + sin(39 * angle + height / 5)) ** 2
                z -= 0.32 * (1 - cos(4 * angle)) + 0.12 * sin(19 * angle)
            vertices.append((r * cos(angle), r * sin(angle), z))
    for start in range(0, len(vertices) - count, count):
        for index in range(count):
            a = start + index
            b = start + (index + 1) % count
            faces.append((a, b, b + count, a + count) if bowl else (a, a + count, b + count, b))
    if bowl:
        faces.extend([tuple(reversed(range(count))), tuple(range(len(vertices) - count, len(vertices)))])
    else:
        faces.append(tuple(range(count)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.999
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _check_fit(d, bowl, film, grains):
    """Measure the finished meshes at the rim, tap sites and grain contact points."""
    bpy.context.view_layer.update()
    rim = max(v.co.z for v in bowl.data.vertices)
    outer = max(v.co.x for v in bowl.data.vertices if v.co.z == rim)
    inner = min(v.co.x for v in bowl.data.vertices if v.co.z == rim and v.co.x > 0 and v.co.y == 0)
    top = max(v.co.z for v in film.data.vertices)
    span = max(v.co.x for v in film.data.vertices if v.co.z == top)
    drop = top - min(v.co.z for v in film.data.vertices if v.co.x > 0 and v.co.y == 0)

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    check("Bowl diameter", outer * 2, d["diameter"])
    check("Film underside", top - d["film_thickness"], rim)
    check("Film radius", span, outer)
    check("Folded sheet width", 2 * (span + drop), d["film_side"])
    if drop <= 0 or min(v.co.z for v in film.data.vertices) <= 0:
        raise ValueError("The film must wrap the lip and clear the table")
    extent = 0.0
    for grain in grains:
        points = [grain.matrix_world @ vertex.co for vertex in grain.data.vertices]
        check("Grain contact", min(p.z for p in points), top)
        extent = max(extent, max(hypot(p.x, p.y) for p in points))
    if len(grains) != 5 or any(
        (a.location - b.location).length < d["grain_length"] for a, b in combinations(grains, 2)
    ):
        raise ValueError("Place five separate grains at the centre")
    # Each tap lies on a measured circular section. Reserve 1 cm around a fingertip on the free span.
    radii = sorted((v.co.x for v in film.data.vertices if v.co.z == top and v.co.x > 0 and v.co.y == 0), reverse=True)
    for position, offset in zip(radii, d["taps_from_rim"], strict=True):
        check("Tap distance", outer - position, offset)
        if offset and not extent + 1 < position < inner - 1:
            raise ValueError("Tap clear of the rice and the supported lip")
    print(f"Drum diameter {outer * 2:g} cm, side fold {drop:g} cm, five grains at {top:g} cm within {extent:.2f} cm")
    print("Tap offsets from lip (cm):", [round(outer - r, 2) for r in radii])


def assemble() -> None:
    """Stretch the film across a hollow bowl and set the five grains on top."""
    d = dimensions()
    r, h, wall = d["diameter"] / 2, d["height"], d["wall"]
    plastic = material("Ocean blue", (0.008, 0.14, 0.31), (1, 1, 5), 0.003, 0.32)
    profile = [
        (r - 2, 0),
        (r - 1.4, 0.08),
        (r - 0.7, 0.45),
        (r - 0.2, 1.1),
        (r, 1.9),
        (r, h),
        (r - wall, h),
        (r - wall, 2),
        (r - 0.7, 1.1),
        (r - 1.5, 0.5),
        (r - 2, wall),
    ]
    bowl = _surface("Bowl", profile, plastic, bowl=True)
    wrap = material("Transparent film", (0.66, 0.86, 0.94), (2, 2, 2), 0.002, 0.12)
    wrap.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.42
    top = h + d["film_thickness"]
    head = [(r - offset, top) for offset in reversed(d["taps_from_rim"])]
    film = _surface("Film", [*head, (r, top - (d["film_side"] / 2 - r))], wrap)
    rice = material("Long grain", (0.97, 0.85, 0.59), (1, 7, 3), 0.01)
    grains = []
    for x, y, angle in [
        (-1.26, 0.15, 0.6),
        (-0.48, -0.75, -0.5),
        (0, 0.29, -0.3),
        (0.89, 0.8, 1.2),
        (1.21, -0.56, 0.4),
    ]:
        w = d["grain_width"]
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(x, y, top + w / 2))
        grain = bpy.context.object
        grain.name = "Rice"
        grain.scale = (d["grain_length"], w, w)
        grain.rotation_euler.z = angle
        grain.data.materials.append(rice)
        grains.append(grain)
    # The marked tap spot lies on the left, as in the drawings.
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.004, location=(d["taps_from_rim"][1] - r, 0, top + 0.002))
    bpy.context.object.name = "Tap mark"
    bpy.context.object.data.materials.append(material("Teal ink", (0.004, 0.1, 0.09), (1, 1, 1), 0.001, 0.4))
    _check_fit(d, bowl, film, grains)
    table = material("Apricot table", (0.82, 0.52, 0.33), (0.3, 5, 1), 0.009)
    box("Table", (0, 0, -1), (120, 120, 2), table, 0)
    for position, power, size in [((-21, -16, 29), 6100, 18), ((13, 9, 20), 3600, 10)]:
        light(position, Vector((0, 0, h)), power, size)
