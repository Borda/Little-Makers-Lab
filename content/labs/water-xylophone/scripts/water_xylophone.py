"""Build the three matching drinking glasses for the water xylophone.

Purpose: Give the illustrator a consistent row of glasses with visible fill levels and a wooden spoon.
Scope: Read centimetres and millilitres from out/geometry.json. The water fills are static closed meshes.
    The geometry demonstrates the relative amounts and headroom for the three trials rather than their pitches.
Usage: Run make model water-xylophone or make render water-xylophone from the project root.
Outputs: Add the table, glasses, water, spoon and area lamps to the common Blender studio.
Failure: Raise ValueError if the glasses overlap, the model has insufficient capacity or a fill's mesh differs
    from the stated millilitres.
Used by: tools/studio.py during the geometry check and the two realistic cover renders.
"""

from math import cos, isclose, sin, tau

import bmesh
import bpy
from geometry import check_length, mesh_bounds
from studio import box, dimensions, light, material


def _vessel(name, profile, position, finish):
    """Turn a radial section into a closed mesh with flat top and bottom faces."""
    count = 96
    verts = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range((len(profile) - 1) * count, len(profile) * count))]
    for start in range(0, (len(profile) - 1) * count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    vessel = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(vessel)
    vessel.location = position
    vessel.data.materials.append(finish)
    for face in mesh.polygons[2:]:
        face.use_smooth = True
    return vessel


def _check_fit(glass, liquid, volume):
    """Measure the open cavity and verify the assembled water volume and position."""
    floor = glass.data.polygons[1]
    wall = glass.data.vertices[-1].co.length_squared - floor.center.z**2
    rim = max(vertex.co.z for vertex in glass.data.vertices)
    capacity = floor.area * (rim - floor.center.z)
    if capacity < 200:
        raise ValueError(f"Vessel capacity must be at least 200 mL, measured {capacity:.2f} mL")
    if liquid is None:
        print(f"Tap trial: 0 mL, {rim - floor.center.z:.2f} cm to rim")
        return
    mesh = bmesh.new()
    mesh.from_mesh(liquid.data)
    measured = mesh.calc_volume()
    mesh.free()
    lower = min(vertex.co.z for vertex in liquid.data.vertices)
    upper = max(vertex.co.z for vertex in liquid.data.vertices)
    radial = max(vertex.co.x**2 + vertex.co.y**2 for vertex in liquid.data.vertices)
    if not isclose(measured, volume, abs_tol=0.01):
        raise ValueError(f"Measured {measured:.2f} mL of water, expected {volume:g} mL")
    if not isclose(lower, floor.center.z, abs_tol=0.00001) or upper >= rim or radial > wall + 0.00001:
        raise ValueError("The water must sit against the floor inside the open glass")
    print(f"Tap trial: {measured:.0f} mL, water depth {upper - lower:.2f} cm, {rim - upper:.2f} cm to rim")


def _tin_row(d, water) -> None:
    """Measure the four taped tins and their fills without changing the glass illustration."""
    radius, base, height = d["tin_radius"], d["tin_base"], d["tin_height"]
    outer = radius + d["tin_wall"]
    tape, edge = d["tape_thickness"], height - d["tape_drop"]
    volumes = d["tin_water_ml"]
    if len(volumes) != 4 or volumes[:2] + volumes[3:] != d["water_ml"] or not volumes[1] < volumes[2] < volumes[3]:
        raise ValueError("Keep the three glass fills and one intermediate tuning fill")
    # Include the folded tape in the envelope on both sides of the rim.
    profile = [
        (outer, 0),
        (outer, edge),
        (outer + tape, edge),
        (outer + tape, height + tape),
        (radius - tape, height + tape),
        (radius - tape, edge),
        (radius, edge),
        (radius, base),
    ]
    metal = material("Food tin", (0.68, 0.72, 0.76), (1, 1, 1), 0)
    previous = None
    print("Taped tin trials")
    for index, volume in enumerate(volumes):
        position = ((index - 1.5) * d["spacing"], 20, 0)
        tin = _vessel("Taped tin", profile, position, metal)
        tin.hide_render = True
        (left, right), _, (bottom, top) = mesh_bounds(tin)
        check_length("Tin bottom", bottom, 0)
        check_length("Taped height", top, height + tape)
        if previous is not None:
            if left <= previous:
                raise ValueError("Taped rims must have a gap")
            print(f"Taped rim gap: {left - previous:.2f} cm")
        previous = right
        fill = None
        if volume:
            level = base + volume / tin.data.polygons[1].area
            if level >= edge:
                raise ValueError("Water must stay below the tape")
            fill = _vessel("Tin water", [(radius, base), (radius, level)], position, water)
            fill.hide_render = True
            print(f"Water to tape: {edge - level:.2f} cm")
        _check_fit(tin, fill, volume)


def assemble() -> None:
    """Set up three matched glasses and a wooden spoon below them."""
    d = dimensions()
    clear = material("Drinking glass", (0.94, 0.99, 1.0), (1, 1, 1), 0, 0.09)
    water = material("Pale blue water", (0.42, 0.72, 0.95), (1, 1, 1), 0, 0.065)
    for finish, index in ((clear, 1.47), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = index

    radius, rim, base = d["inner_radius"], d["rim"], d["base"]
    outer = radius + d["wall"]
    if d["spacing"] <= outer * 2:
        raise ValueError("The three glasses need a gap between them")
    # Use the polygon area rather than a perfect circle so volume matches the finished mesh.
    area = 96 / 2 * radius**2 * sin(tau / 96)
    profile = [
        (outer - 0.08, 0),
        (outer, 0.09),
        (outer, rim - 0.06),
        (outer - 0.05, rim),
        (radius, rim),
        (radius, base),
    ]
    for index, volume in enumerate(d["water_ml"]):
        position = ((index - 1) * d["spacing"], 0.8, 0)
        vessel = _vessel("Glass", profile, position, clear)
        fill = None
        if volume:
            fill = _vessel("Water", [(radius, base), (radius, base + volume / area)], position, water)
        _check_fit(vessel, fill, volume)
    print(f"Glass-to-glass gap: {d['spacing'] - 2 * outer:.2f} cm")
    _tin_row(d, water)

    # A shallow sculpted spoon bowl and rounded handle rest flat with the glasses behind them.
    wood = material("Oiled beech", (0.68, 0.32, 0.12), (0.12, 9.0, 7.0), 0.020, 0.42)
    bowl = _vessel(
        "Wooden spoon bowl",
        [(0.48, 0), (0.82, 0.17), (1, 0.58), (0.92, 0.65), (0.72, 0.39), (0.35, 0.25)],
        (-7.7, -6.3, 0),
        wood,
    )
    bowl.scale = (3.15, 2.1, 1)
    box("Wooden spoon handle", (1.7, -6.3, 0.3), (15.8, 1.15, 0.6), wood, 0.27)
    surface = material("Warm slate tabletop", (0.25, 0.30, 0.34), (11, 11, 11), 0.012)
    box("Table", (0, 0, -1), (250, 140, 2), surface, 0.2)
    light((-20, -8, 25), (0, 0, 2), 14500, 22)
    light((10, 14, 19), (0, 0, 3), 11000, 13)
    light((0, -18, 30), (0, 0, 0), 6500, 27)
