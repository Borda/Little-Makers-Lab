"""Set out three equal wet circles on a dark plate above the numbers that name them.

Purpose: Check the measured arrangement used to compare plain water and two strengths of salt solution.
Scope: Read the prepared centimetre dimensions from out/geometry.json. Wet circles are idealised films for
    footprint and plate contact checks. The saved scene shows the wet start, so it does not reveal the result.
Usage: Run make model salt-crystals or make render salt-crystals from the repository root.
Outputs: Add the plate, three wet circles, a numbered sheet and a tabletop to the shared studio and report the checked sample dimensions.
Failure: Raise ValueError before scene export if any sample misses the flat floor or overlaps another sample,
    or if the plate hides a number.
Used by: tools/studio.py for lab geometry verification and both opening views.
"""

from math import cos, dist, isclose, pi, sin, tau

import bpy
from liquids import liquid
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
    """Measure the three wet footprints and check floor contact before drawing the domed films."""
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


def _film(d, x, water):
    """Shape one spread sample as a shallow dome that holds the measured volume."""
    radius, rings, n = d["sample_diameter"] / 2, 14, 96
    # A paraboloid holds half the volume of the cylinder around it.
    height = 2 * d["sample_volume"] / (pi * radius**2)
    floor = d["floor_height"]
    vertices = [(x, 0, floor + height)]
    for ring in range(1, rings + 1):
        r = radius * ring / rings
        z = floor + 0.001 + (height - 0.001) * (1 - (r / radius) ** 2)
        vertices += [(x + r * cos(tau * i / n), r * sin(tau * i / n), z) for i in range(n)]
    faces: list[tuple] = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    for ring in range(rings - 1):
        a, b = 1 + ring * n, 1 + (ring + 1) * n
        faces += [(a + i, b + i, b + (i + 1) % n, a + (i + 1) % n) for i in range(n)]
    faces.append(tuple(reversed(range(1 + (rings - 1) * n, 1 + rings * n))))
    mesh = bpy.data.meshes.new("Wet circle")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(water)
    for face in mesh.polygons[:-1]:
        face.use_smooth = True
    film = bpy.data.objects.new("Wet circle", mesh)
    bpy.context.collection.objects.link(film)


def _sheet(d, centres):
    """Lay the numbered sheet under the plate and check that every number stays in view."""
    front = d["paper_rear"] - d["paper_width"]
    thick = d["paper_thickness"]
    white = material("White paper", (0.86, 0.87, 0.85), (3, 3, 3), 0.002)
    middle = (d["paper_rear"] + front) / 2
    box("Numbered paper", (0, middle, -thick / 2), (d["paper_length"], d["paper_width"], thick), white, 0)
    ink = material("Dark pencil line", (0.02, 0.05, 0.09), (4, 4, 4), 0)
    for number, x in enumerate(centres, 1):
        bpy.ops.object.text_add()
        digit = bpy.context.object
        digit.name = f"Number {number}"
        digit.data.body = str(number)
        digit.data.size = d["number_size"]
        digit.data.offset = 0.025
        digit.data.materials.append(ink)
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        digit.location = (x, -d["number_row"], 0.002)
        half = digit.dimensions.y / 2
        if min(d["number_row"] - half - d["plate_radius"], -front - d["number_row"] - half) < 0.2:
            raise ValueError(f"Number {number} does not fit between the plate and the edge of the paper")
    print(
        f"Numbers {centres[1] - centres[0]:g} cm apart in front of the plate on a sheet {d['paper_length']:g} cm wide"
    )


def assemble() -> None:
    """Check all sample positions and show the wet circles before anything dries."""
    d = dimensions()
    plate = _plate(d)
    pitch = d["sample_pitch"]
    centres = (-pitch, 0, pitch)
    _check_samples(d, plate, centres)
    fourth, radius = (0, pitch), d["sample_diameter"] / 2
    gap = min(dist(fourth, (x, 0)) for x in centres) - 2 * radius
    margin = d["well_radius"] - pitch - radius
    if min(gap, margin) <= 0:
        raise ValueError("The optional fourth circle does not fit above number 2")
    print(f"Optional fourth circle: {gap:g} cm to its neighbour, {margin:g} cm to the edge of the flat base")

    water = material("Pale blue water", (0.30, 0.68, 0.92), (1, 1, 1), 0)
    liquid(water, tint=(0.10, 0.42, 0.80), transmission=0.6)
    for x in centres:
        _film(d, x, water)
    _sheet(d, centres)

    table = material("Warm maple table", (0.59, 0.43, 0.26), (0.5, 10, 4), 0.012)
    box("Table", (0, 0, -1 - d["paper_thickness"]), (80, 80, 2), table, 0)
    light((-12, -9, 18), (0, 0, 0), 3500, 10)
    light((10, 8, 15), (0, 0, 0), 1500, 8)
