"""Model household plastic basins and their water fills in centimetres.

Purpose: Give the shallow-water experiments matching molded walls and wet footprints.
Scope: Interior dimensions refer to the straight walls, with inset corners and an outward lip.
Usage: Call molded_basin for the shell and shallow_fill for an unobstructed water volume.
Outputs: Add smooth-sided Blender meshes with a solid basin floor and a flat water surface.
Failure: Blender mesh construction errors propagate; the lab checks the dimensions and fit.
Used by: Shallow-water activity models in the workshop studio, including the foil boat and breakwater.
"""

from math import cos, pi, sin

import bpy


def rounded_perimeter(length: float, width: float, radius: float, z: float) -> list[tuple[float, float, float]]:
    """Trace the basin footprint counterclockwise, retaining straight sides between rounded corners."""
    corners = ((1, 1), (-1, 1), (-1, -1), (1, -1))
    return [
        (sx * (length / 2 - radius) + radius * cos(angle), sy * (width / 2 - radius) + radius * sin(angle), z)
        for corner, (sx, sy) in enumerate(corners)
        for angle in ((corner + step / 8) * pi / 2 for step in range(9))
    ]


def _profile_mesh(
    name: str, profiles: list[tuple[float, float, float, float]], finish: bpy.types.Material
) -> bpy.types.Object:
    """Connect successive footprints and close the two horizontal ends."""
    rings = [rounded_perimeter(*profile) for profile in profiles]
    stride = len(rings[0])
    faces = [tuple(reversed(range(stride))), tuple(range((len(rings) - 1) * stride, len(rings) * stride))]
    for offset in range(0, (len(rings) - 1) * stride, stride):
        for i in range(stride):
            a, b = offset + i, offset + (i + 1) % stride
            faces.append((a, b, b + stride, a + stride))

    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([point for ring in rings for point in ring], [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons[2:]:
        face.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def molded_basin(
    length: float, width: float, base: float, wall: float, height: float, corner: float, finish: bpy.types.Material
) -> bpy.types.Object:
    """Construct the shell with a flared outer wall and a rounded rollover along its rim."""
    top = base + height
    return _profile_mesh(
        "Molded plastic basin",
        [
            (length + wall, width + wall, corner + wall / 2, 0),
            (length + 2 * wall, width + 2 * wall, corner + wall, base),
            (length + 2 * wall, width + 2 * wall, corner + wall, top - 0.3),
            (length + 4 * wall, width + 4 * wall, corner + 2 * wall, top - 0.15),
            (length + 3.6 * wall, width + 3.6 * wall, corner + 1.8 * wall, top),
            (length + 0.7 * wall, width + 0.7 * wall, corner + 0.35 * wall, top),
            (length, width, corner, top - 0.25),
            (length, width, corner, base),
        ],
        finish,
    )


def shallow_fill(
    length: float, width: float, base: float, depth: float, corner: float, finish: bpy.types.Material
) -> bpy.types.Object:
    """Fill the molded interior with a closed mesh at the measured water depth."""
    # A small inset keeps the water and plastic boundaries from occupying the same plane.
    profile = (length - 0.004, width - 0.004, corner)
    return _profile_mesh("Water", [(*profile, base + 0.002), (*profile, base + depth)], finish)
