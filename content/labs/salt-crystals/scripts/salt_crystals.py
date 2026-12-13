"""Set out three equal sample circles on a dark plate and illustrate the dry residues.

Purpose: Check the measured arrangement used to compare plain water and two strengths of salt solution.
Scope: Read the prepared centimetre dimensions from out/geometry.json. Wet circles are idealised films for
    footprint and plate contact checks. The saved scene illustrates the dry stage with stylised crystals.
Usage: Run make model salt-crystals or make render salt-crystals from the repository root.
Outputs: Add the plate, dry crystal grains and a tabletop to the shared studio and report the checked sample dimensions.
Failure: Raise ValueError before scene export if any sample misses the flat floor or overlaps another sample.
Used by: tools/studio.py for lab geometry verification and both opening views.
"""

from math import cos, isclose, pi, sin, tau
from random import Random

import bpy
from studio import box, dimensions, light, material


def _plate(d):
    """Turn a glazed plate with a flat well and a shallow raised edge."""
    well, rim, lip = d["well_radius"], d["plate_radius"], d["rim_height"]
    profile = [
        (well, 0),
        (rim - 0.18, lip - 0.24),
        (rim, lip - 0.08),
        (rim - 0.07, lip),
        (rim - 0.23, lip),
        (rim - 0.35, lip - 0.04),
        (well + 0.2, d["floor_height"] + 0.12),
        (well, d["floor_height"]),
    ]
    n = 120
    vertices = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    faces.append(tuple(range(len(vertices) - n, len(vertices))))
    mesh = bpy.data.meshes.new("Saucer profile")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material("Midnight glaze", (0.017, 0.04, 0.069), (4, 4, 4), 0.003, 0.25))
    for face in mesh.polygons[1:-1]:
        face.use_smooth = True
    dish = bpy.data.objects.new("Dark plate", mesh)
    bpy.context.collection.objects.link(dish)
    return dish


def _check_samples(d, plate, centres):
    """Measure the three wet footprints and check floor contact before showing the dry stage."""
    floor = plate.data.polygons[-1]
    floor_radius = plate.data.vertices[floor.vertices[0]].co.xy.length
    floor_z = floor.center.z
    radius = d["sample_diameter"] / 2
    depth = d["sample_volume"] / (pi * radius**2)
    right_edge = -floor_radius
    closest_gap = floor_radius
    for x in centres:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96, radius=radius, depth=depth, location=(x, 0, floor_z + depth / 2)
        )
        sample = bpy.context.object
        points = [sample.matrix_world @ vertex.co for vertex in sample.data.vertices]
        left, right = min(point.x for point in points), max(point.x for point in points)
        gap = left - right_edge
        if gap <= 0 or max(point.xy.length for point in points) >= floor_radius:
            raise ValueError(f"Wet sample at {x:g} cm does not fit with a clear gap")
        if not isclose(right - left, d["sample_diameter"], abs_tol=0.00001):
            raise ValueError(f"Wet sample at {x:g} cm has the wrong diameter")
        if not isclose(min(point.z for point in points), floor_z, abs_tol=0.00001):
            raise ValueError(f"Wet sample at {x:g} cm misses the plate floor")
        if (
            not isclose(sample.dimensions.z, depth, abs_tol=0.00001)
            or max(point.z for point in points) >= d["rim_height"]
        ):
            raise ValueError(f"Wet sample at {x:g} cm has the wrong depth")
        if right_edge > -floor_radius:
            closest_gap = min(gap, closest_gap)
        right_edge = right
        bpy.data.objects.remove(sample, do_unlink=True)
    print(
        f"Three {d['sample_diameter']:g} cm films, {depth:.3f} cm nominal depth for {d['sample_volume']:g} mL each, "
        f"{closest_gap:g} cm nearest sample gap on {2 * floor_radius:g} cm flat base"
    )


def assemble() -> None:
    """Check all sample positions and show illustrative salt deposits in the two brines."""
    d = dimensions()
    plate = _plate(d)
    pitch = d["sample_pitch"]
    _check_samples(d, plate, (-pitch, 0, pitch))

    salt = material("White salt grains", (0.88, 0.91, 0.91), (9, 9, 9), 0.007, 0.38)
    rng = Random(31)
    # Jittered lattice leaves gaps around the grains. These counts illustrate a
    # difference in salt amount without predicting a crystal count or shape.
    for centre, density in ((0, 0.62), (pitch, 0.95)):
        for i in range(-5, 6):
            for j in range(-5, 6):
                x = 0.30 * i + rng.uniform(-0.035, 0.035)
                y = 0.30 * j + rng.uniform(-0.035, 0.035)
                if x * x + y * y > (d["sample_diameter"] / 2 - 0.15) ** 2 or rng.random() > density:
                    continue
                side = rng.uniform(0.055, 0.15)
                grain = box("Salt crystal", (centre + x, y, d["floor_height"] + side / 2), (side,) * 3, salt, 0.008)
                grain.rotation_euler.z = rng.uniform(0, tau)

    table = material("Warm maple", (0.59, 0.43, 0.26), (0.5, 10, 4), 0.012)
    box("Table", (0, 0, -1), (80, 80, 2), table, 0)
    light((-12, -9, 18), (0, 0, 0), 3500, 10)
    light((10, 8, 15), (0, 0, 0), 1500, 8)
