"""Build two open notebooks with alternating leaves and measure the overlap.

Purpose: Give the publication an editable model of the paper stacks and the outward-facing notebook spines.
Scope: Read centimetres and sheet counts from out/geometry.json. The central contact stack has one layer per leaf.
    Each leaf has a short ramp from its binding to the common stack. The static scene uses the middle trial.
Usage: Run make model woven-notebooks or make render woven-notebooks from the repository root.
Outputs: Save a lit scene with the notebooks and print shared overlap and stack thickness for all three counts.
Failure: Raise ValueError when the chosen leaves do not fit, collide, or fail to alternate through the central overlap.
Used by: Standalone model preparation and the illustrated openings for the interleaved notebooks lab.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _leaf(d, side, index, finish):
    """Build one continuous paper surface between its spine and overlapping flat section."""
    width, length, thickness = d["leaf_width"], d["leaf_height"], d["leaf_thickness"]
    outer = width - d["overlap"] / 2
    slot = (0 if side < 0 else 1) + 2 * index
    cover_top = d["cover_thickness"] * (1 if side < 0 else 2)
    root_height = cover_top + thickness * (index + 0.5)
    stack_height = 2 * d["cover_thickness"] + thickness * (slot + 0.5)
    # The outer edge at each spine rises into a shared flat stack, with the ramp outside it.
    profile = (
        (side * outer, root_height),
        (side * d["overlap"] / 2, stack_height),
        (-side * d["overlap"] / 2, stack_height),
    )
    vertices = [(x, y, z) for x, z in profile for y in (-length / 2, length / 2)]
    faces = [(0, 1, 3, 2), (2, 3, 5, 4)]
    if side > 0:
        faces = [tuple(reversed(face)) for face in faces]
    mesh = bpy.data.meshes.new("Notebook leaf")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    page = bpy.data.objects.new("Left leaf" if side < 0 else "Right leaf", mesh)
    bpy.context.collection.objects.link(page)
    page.data.materials.append(finish)
    solid = page.modifiers.new("Sheet thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    return page


def _verify_stack(d, leaves, count):
    """Check both page sizes and measure contact bands using the actual mesh surfaces."""
    tolerance = 0.00001
    thickness = d["leaf_thickness"]
    base = 2 * d["cover_thickness"]
    for index, leaf in enumerate(leaves):
        vertices = [vertex.co for vertex in leaf.data.vertices]
        xs, ys, _ = zip(*vertices)
        if not isclose(max(xs) - min(xs), d["leaf_width"], abs_tol=tolerance):
            raise ValueError("A leaf cannot reach back to its own spine")
        if not isclose(max(ys) - min(ys), d["leaf_height"], abs_tol=tolerance):
            raise ValueError("Both notebooks must have matching side edges")
        overlap = abs(vertices[2].x - vertices[4].x)
        if not isclose(overlap, d["overlap"], abs_tol=tolerance):
            raise ValueError("All leaves must share the same overlap length")
        for vertex in vertices[2:]:
            if not isclose(vertex.z - thickness / 2, base, abs_tol=tolerance):
                raise ValueError("The interleaved leaves must touch without stacking through one another")
        if not (vertices[0].x < 0 if index % 2 == 0 else vertices[0].x > 0):
            raise ValueError("The two notebooks must alternate in the stack")
        base = vertices[2].z + thickness / 2
    print(
        f"Notebook fit verified: {count} sheets per book, {d['overlap']:g} cm overlap, "
        f"{base - 2 * d['cover_thickness']:.3f} cm stack thickness"
    )


def assemble() -> None:
    """Stage two fully opened notebooks with a small ruler near the overlapping edges."""
    d = dimensions()
    small, middle, large = d["trials"]
    width, length = d["leaf_width"], d["leaf_height"]
    cover, paper = d["cover_thickness"], d["leaf_thickness"]
    if not 0 < small < middle < large <= d["notebook_sheets"] or not 0 < d["overlap"] < width:
        raise ValueError("Use increasing counts of available sheets and keep the overlap short of the spines")
    cyan = material("Teal card cover", (0.03, 0.30, 0.31), (15, 15, 20), 0.008, 0.55)
    amber = material("Golden card cover", (0.87, 0.35, 0.048), (15, 15, 20), 0.008, 0.55)
    warm = material("Natural notebook paper", (0.93, 0.86, 0.70), (18, 19, 20), 0.003, 0.71)
    cool = material("White notebook paper", (0.84, 0.89, 0.89), (18, 19, 20), 0.003, 0.71)
    ink = material("Muted rules", (0.20, 0.28, 0.39), (10, 10, 10), 0)
    ruler = material("Maple ruler", (0.67, 0.39, 0.15), (0.5, 11, 12), 0.006, 0.52)
    desk = material("Smoky blue tabletop", (0.26, 0.35, 0.4), (7, 7, 7), 0.015, 0.76)
    for count in (small, large, middle):
        leaves = [_leaf(d, side, index, finish) for index in range(count) for side, finish in ((-1, cool), (1, warm))]
        _verify_stack(d, leaves, count)
        if count != middle:
            for leaf in leaves:
                bpy.data.objects.remove(leaf, do_unlink=True)

    # The spare leaves and front covers fold out of the way. Only the two back covers overlap.
    spine = width - d["overlap"] / 2
    reserve = paper * (d["notebook_sheets"] - middle)
    for side, finish, page in ((-1, cyan, cool), (1, amber, warm)):
        z = cover * (0.5 if side < 0 else 1.5)
        # Wide card borders stay visible around the thinner paper, especially in print.
        box("Overlapping back cover", (side * (spine - width / 2), 0, z), (width, length + 0.8, cover), finish, 0.008)
        outer_x = side * (spine + width / 2)
        box(
            "Open front cover",
            (outer_x + side * 0.23, 0, cover / 2),
            (width + 0.46, length + 0.8, cover),
            finish,
            0.008,
        )
        box(
            "Pages folded outward",
            (outer_x, 0, cover + reserve / 2),
            (width - 0.16, length - 0.2, reserve),
            page,
            0.012,
        )
        for index in range(-10, 11):
            box("Notebook rule", (outer_x, 0.85 * index, cover + reserve + 0.001), (width - 1.2, 0.065, 0.002), ink, 0)
        box(
            "Woven binding",
            (side * spine, 0, cover + reserve / 2),
            (0.25, length + 0.4, cover + reserve + 0.04),
            finish,
            0.028,
        )

    box("Ruler", (0, -12.8, 0.11), (15, 2.2, 0.22), ruler, 0.07)
    for index in range(-7, 8):
        box("Centimetre mark", (index, -11.94, 0.221), (0.035, 0.34, 0.002), ink, 0)
    box("Table", (0, 0, -0.5), (250, 250, 1), desk, 0.1)
    for position, power, size in [((-19, -20, 42), 12500, 25), ((29, 14, 33), 7500, 20)]:
        light(position, (0, 0, 1), power, size)
