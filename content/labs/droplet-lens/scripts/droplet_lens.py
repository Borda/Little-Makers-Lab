"""Build the tabletop water-drop magnifier and measure the viewing stack.

Purpose: Give the studio a dimensioned view of the clear plastic held above identical marks, with the wet trial centred.
Scope: Read centimetres from out/geometry.json. Check the paper, the matching supports, the plastic and both illustrative drop
    profiles. The dry baseline has the same supports and no drop. The meshes specify placement and do not predict magnification.
Usage: Run make model droplet-lens or make render droplet-lens from the repository root.
Outputs: Populate the shared Blender scene and log the measured fit for all three variants before saving the single-drop scene.
Failure: Raise ValueError when a support, a mark or a drop does not fit the measured assembly.
Used by: The per-lab workspace prepared by tools/build.py and loaded by tools/studio.py.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _pencil(length, height, y, finish, wood, graphite):
    """Make a hexagonal pencil whose flat sides touch the paper and support the plastic."""
    radius = height / sqrt(3)
    # The horizontal pair of hexagon edges sets the exact top and bottom support faces.
    rim = [(radius * cos(pi * i / 3), radius * sin(pi * i / 3)) for i in range(6)]
    vertices = [(x, dy, dz) for x in (-length / 2, length / 2 - 0.8) for dy, dz in rim]
    vertices += [(length / 2 - 0.15, dy * 0.2, dz * 0.2) for dy, dz in rim]
    vertices.append((length / 2, 0, 0))
    sides = [
        (level + i, level + (i + 1) % 6, level + (i + 1) % 6 + 6, level + i + 6) for level in (0, 6) for i in range(6)
    ]
    faces = [tuple(reversed(range(6))), *sides, *((12 + i, 12 + (i + 1) % 6, 18) for i in range(6))]
    mesh = bpy.data.meshes.new("Sharpened hexagonal pencil")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    pencil = bpy.data.objects.new("Hexagonal pencil", mesh)
    bpy.context.collection.objects.link(pencil)
    pencil.location.y = y
    for finish_material in (finish, wood, graphite):
        pencil.data.materials.append(finish_material)
    for face in mesh.polygons[7:]:
        face.material_index = 1 if face.index < 13 else 2
    return pencil


def _drop(x, z, radius, height, water):
    """Build a spherical cap with a flat contact face and a rounded water-air boundary."""
    sphere_radius = (radius**2 + height**2) / (2 * height)
    segments = 48
    # Include the exact contact ring and a single peak so the measured cap has its given size.
    vertices = []
    for ring in range(12):
        dz = height * ring / 12
        level_radius = sqrt(sphere_radius**2 - (sphere_radius - height + dz) ** 2)
        vertices.extend(
            (level_radius * cos(2 * pi * i / segments), level_radius * sin(2 * pi * i / segments), dz)
            for i in range(segments)
        )
    peak = len(vertices)
    vertices.append((0, 0, height))
    faces = [tuple(reversed(range(segments)))]
    for ring in range(11):
        start = ring * segments
        faces.extend(
            (start + i, start + (i + 1) % segments, start + (i + 1) % segments + segments, start + i + segments)
            for i in range(segments)
        )
    start = 11 * segments
    faces.extend((start + i, start + (i + 1) % segments, peak) for i in range(segments))
    mesh = bpy.data.meshes.new("Water drop cap")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    drop = bpy.data.objects.new("Water drop", mesh)
    bpy.context.collection.objects.link(drop)
    drop.location = (x, 0, z)
    drop.data.materials.append(water)
    for face in mesh.polygons[1:]:
        face.use_smooth = True
    return drop


def _bounds(obj):
    """Measure finished mesh bounds in bench coordinates."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(corner) for corner in evaluated.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners, strict=True))


def _check_fit(d, paper, pencils, plastic, marks):
    """Check that the stack is level and leaves both test marks visible from above."""
    plastic_x, plastic_y, (bottom, top) = _bounds(plastic)
    paper_top = _bounds(paper)[2][1]
    thickness = d["pencil"][1]
    for pencil in pencils:
        (x0, x1), (y0, y1), (low, high) = _bounds(pencil)
        if not (
            isclose(low, paper_top, abs_tol=1e-5)
            and isclose(high, bottom, abs_tol=1e-5)
            and x0 < plastic_x[0] < plastic_x[1] < x1
            and plastic_y[0] < y0 < y1 < plastic_y[1]
        ):
            raise ValueError("Seat the plastic flat on both pencils")
    for mark in marks:
        (x0, x1), (y0, y1), (low, high) = _bounds(mark)
        if not (
            plastic_x[0] < x0 < x1 < plastic_x[1]
            and plastic_y[0] < y0 < y1 < plastic_y[1]
            and isclose(low, paper_top, abs_tol=1e-5)
            and high < bottom
            and _bounds(pencils[0])[1][1] < y0 < y1 < _bounds(pencils[1])[1][0]
        ):
            raise ValueError("Keep both marks inside the viewing area between the pencils")
    if not isclose(bottom - paper_top, thickness, abs_tol=1e-5):
        raise ValueError("The matched pencil faces set the air gap")
    measured_spacing = marks[1].location.x - marks[0].location.x
    if not isclose(measured_spacing, d["letter_spacing"], abs_tol=1e-5):
        raise ValueError("Keep the two marks one set distance apart")
    print(f"Dry control: air gap {bottom - paper_top:.2f} cm, marks {measured_spacing:.2f} cm apart")
    return top


def assemble() -> None:
    """Check the dry and wet assemblies and keep one drop for the opening illustration."""
    d = dimensions()
    desk = material("Dark teal tabletop", (0.055, 0.19, 0.22), (2, 14, 14), 0.02, 0.65)
    white = material("Warm white paper", (0.93, 0.89, 0.82), (16, 16, 16), 0.003)
    colours = (
        material("Persimmon lacquer", (0.78, 0.1, 0.044), (24, 24, 4), 0.004),
        material("Golden pencil lacquer", (0.92, 0.49, 0.015), (24, 24, 4), 0.004),
    )
    wood = material("Bare cedar", (0.68, 0.41, 0.21), (0.5, 65, 65), 0.015)
    graphite = material("Graphite", (0.025, 0.02, 0.024), (12, 12, 12), 0.005)
    plastic_material = material("Clear packaging plastic", (0.9, 0.97, 1), (7, 7, 7), 0, 0.14)
    water = material("Clear water", (0.98, 1, 1), (6, 6, 6), 0, 0.045)
    for transparent, ior in ((plastic_material, 1.48), (water, 1.333)):
        shader = transparent.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = ior

    paper_z = d["paper"][2]
    length, thickness = d["pencil"]
    box("Tabletop", (0, 0, -0.5), (80, 80, 1), desk, 0)
    paper = box("Sheet with matching letters", (0, 0, paper_z / 2), d["paper"], white, 0)
    pencils = [
        _pencil(length, thickness, side * d["pencil_spacing"] / 2, colour, wood, graphite)
        for side, colour in zip((-1, 1), colours, strict=True)
    ]
    for pencil in pencils:
        pencil.location.z = paper_z + thickness / 2
    plastic = box(
        "Flat clear plastic", (0, 0, paper_z + thickness + d["plastic"][2] / 2), d["plastic"], plastic_material, 0.012
    )

    left_mark = -d["letter_spacing"] / 2
    marks = []
    for x in (left_mark, -left_mark):
        # The same small ring stands in for each handwritten lowercase o.
        bpy.ops.mesh.primitive_torus_add(
            location=(x, 0, paper_z + 0.002), major_radius=d["letter_diameter"] / 2 - 0.016, minor_radius=0.016
        )
        mark = bpy.context.object
        mark.scale.z = 0.125
        mark.data.materials.append(graphite)
        marks.append(mark)
    bpy.context.view_layer.update()
    plastic_top = _check_fit(d, paper, pencils, plastic, marks)
    single, joined = d["drops"][1:]
    if d["drops"][0] != [0, 0] or not (0 < single[0] < joined[0] and 0 < single[1] < joined[1]):
        raise ValueError("Use a dry control and two successively larger droplet profiles")
    for variant, (radius, height) in ((2, joined), (1, single)):
        cap = _drop(left_mark, plastic_top, radius, height, water)
        bpy.context.view_layer.update()
        (x0, x1), (y0, y1), (low, high) = _bounds(cap)
        (left_x0, left_x1), (left_y0, left_y1), _ = _bounds(marks[0])
        if not (
            x0 < left_x0 < left_x1 < x1 < _bounds(marks[1])[0][0]
            and y0 < left_y0 < left_y1 < y1
            and abs(left_mark) + radius < d["plastic"][0] / 2
            and radius < d["plastic"][1] / 2
            and isclose(low, plastic_top, abs_tol=1e-5)
            and isclose(x1 - x0, 2 * radius, abs_tol=1e-5)
            and isclose(high - low, height, abs_tol=1e-5)
        ):
            raise ValueError("Keep the drop entirely on the plastic above just the left mark")
        print(f"{variant} drop(s): {x1 - x0:.2f} cm diameter × {high - low:.3f} cm high, seated on plastic")
        if variant == 2:
            bpy.data.objects.remove(cap, do_unlink=True)

    light((-5, -4, 10), (0, 0, 0), 450, 8)
    light((4, 8, 8), (0, 0, 0), 380, 6)
