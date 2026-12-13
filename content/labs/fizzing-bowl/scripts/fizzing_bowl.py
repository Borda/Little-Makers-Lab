"""Build the open bowl used for the bicarbonate and vinegar observation.

Purpose: Give the illustrated opening a dimensioned view of the bowl, small dose and reaction site.
Scope: Describe one of the identical bowls on a tray. The white powder and edge bubbles show
    what to look for. The geometry does not estimate reaction rate, bubble count or splashing.
Usage: Run make model fizzing-bowl or make lab fizzing-bowl from the repository root.
Outputs: Add the bowl, dose reference, reaction detail, tray and lights to the current scene.
Failure: Raise ValueError if the open bowl or the reference dose does not fit the tested setup.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, pi, sin, tau

import bmesh
import bpy
from studio import box, dimensions, light, material


def _bowl(profile, glaze):
    """Revolve the closed bowl cross-section while leaving the mouth open."""
    sides = 96
    angles = [tau * index / sides for index in range(sides)]
    points = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))]
    for start in range(0, len(points) - sides, sides):
        for index in range(sides):
            a = start + index
            b = start + (index + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    mesh = bpy.data.meshes.new("Open ceramic bowl")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(glaze)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _sample(name, center, radius, depth, finish):
    """Add a dimensioned circular sample at the flat floor."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def assemble() -> None:
    """Check the dose reference, floor fit, and clearance in the open bowl."""
    d = dimensions()
    floor, rim = d["floor"], d["rim_z"]
    bottom, mouth, wall = d["inner_floor_radius"], d["inner_rim_radius"], d["wall"]
    if not (0 < floor < rim and 0 < wall < bottom < mouth):
        raise ValueError("The bowl requires a solid floor, wall and wider open rim.")
    glaze = material("Teal ceramic", (0.05, 0.39, 0.43), (9, 9, 10), 0.008, 0.25)
    powder = material("Bicarbonate powder", (0.95, 0.9, 0.81), (24, 24, 24), 0.023, 0.76)
    violet = material("Violet tray", (0.27, 0.22, 0.37), (8, 8, 8), 0.007)
    sheen = material("Vinegar and bubbles", (0.50, 0.73, 0.80), (15, 15, 15), 0.005, 0.16)
    sheen.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.35
    bowl = _bowl(
        [
            (bottom + wall, 0),
            (bottom + 0.7, 0.4),
            (mouth + wall, rim - 0.13),
            (mouth + wall / 2, rim),
            (mouth, rim),
            (bottom + 0.6, floor + 0.42),
            (bottom, floor),
        ],
        glaze,
    )
    powder_radius, powder_depth = bottom - 0.1, 0.10
    bed = _sample("Bicarbonate", (0, 0, floor + powder_depth / 2), powder_radius, powder_depth, powder)
    dose_radius = 1.12
    dose_depth = d["dose_ml"] / (pi * dose_radius**2)
    dose_x = bottom - dose_radius - 0.04
    dose = _sample(
        "Vinegar dose reference", (dose_x, 0, floor + powder_depth + dose_depth / 2), dose_radius, dose_depth, sheen
    )

    # Compare the real dose mesh with the model's inner floor ring and rim.
    mesh = bmesh.new()
    mesh.from_mesh(dose.data)
    volume = mesh.calc_volume()
    mesh.free()
    inside = max(v.co.xy.length for v in bowl.data.vertices if isclose(v.co.z, floor, abs_tol=0.00001))
    top = dose.location.z + dose.dimensions.z / 2
    if (
        not isclose(volume, d["dose_ml"], abs_tol=0.01)
        or max(bed.dimensions.x / 2, dose_x + dose.dimensions.x / 2) > inside
    ):
        raise ValueError("The powder and reference dose must fit over the flat floor.")
    if top >= bowl.dimensions.z:
        raise ValueError("The reference liquid must leave the bowl open above it.")
    print(
        f"Flat floor {2 * inside:.2f} cm across, dose mesh {volume:.2f} ml, {bowl.dimensions.z - top:.2f} cm below open rim"
    )

    for index in range(20):
        angle = index * 2.39996
        radial = 0.93 * (index / 20) ** 0.5
        size = 0.08 + 0.17 * (index % 7) / 6
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=20, ring_count=10, radius=size, location=(dose_x + radial * cos(angle), radial * sin(angle), top)
        )
        bubble = bpy.context.object
        bubble.name = "Illustrative bubble"
        bubble.data.materials.append(sheen)
        for face in bubble.data.polygons:
            face.use_smooth = True

    box("Tray bottom", (0, 0, -0.22), (15, 13, 0.44), violet, 0.18)
    for x in (-7.35, 7.35):
        box("Tray side", (x, 0, 0.21), (0.3, 12.8, 0.55), violet, 0.13)
    for y in (-6.35, 6.35):
        box("Tray side", (0, y, 0.21), (14.7, 0.3, 0.55), violet, 0.13)
    table = material("Warm maple counter", (0.69, 0.53, 0.40), (3, 12, 12), 0.011)
    box("Worktop", (0, 0, -0.94), (100, 100, 1), table, 0.05)
    light((-12, -9, 19), (0, 0, 1), 4300, 11)
    light((10, 7, 18), (0, 0, 1), 5200, 10)
