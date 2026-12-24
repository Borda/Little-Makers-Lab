"""Build the garden cane with two thermometers and check both heights above the grass.

Purpose: Check the cane, the tape flag, the heights of both thermometer bulbs, the tape reach and the stretch of the rubber bands.
Scope: Work in centimetres from the prepared geometry. The cane stands in a mown lawn up to its tape flag.
    Each thermometer lies on the side of the cane that faces the reader and is held by two rubber bands.
    The view freezes one moment. It does not simulate the cooling of the grass, the air or the thermometers.
Usage: Run make model ground-level-cold or make render ground-level-cold from the project root.
Outputs: Print measurements and leave the cane, both thermometers and the hedge in the shared Blender studio.
Failure: Reject a thermometer that overhangs the cane, a bulb touching the grass, tape too short to wrap,
    or a rubber band that sits loose or stretches too far.
Used by: The studio for the cold near the ground card and the chapter preview.
"""

from math import pi
from random import Random

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from studio import box, dimensions, light, material


def _lawn(d):
    """Scatter a repeatable field of short grass blades on a green turf."""
    green = material("Mown lawn", (0.15, 0.33, 0.05), (0.6, 0.6, 1), 0.09)
    box("Turf", (0, 0, -2), (1200, 1200, 4), green, 0)
    rng = Random(11)
    vertices, faces = [], []
    for _ in range(60000):
        x, y = rng.uniform(-200, 200), rng.uniform(-260, 150)
        dx, dy = rng.uniform(-0.8, 0.8), rng.uniform(-0.8, 0.8)
        tip = rng.uniform(0.7, 1) * d["grass_height"]
        n = len(vertices)
        vertices.extend([(x - 0.25, y, 0), (x + 0.25, y, 0), (x + dx, y + dy, tip)])
        faces.append((n, n + 1, n + 2))
    mesh = bpy.data.meshes.new("Grass")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    grass = bpy.data.objects.new("Grass", mesh)
    bpy.context.collection.objects.link(grass)
    mesh.materials.append(material("Blades", (0.27, 0.5, 0.08), (0.4, 0.4, 0.4), 0))


def _fence(d):
    """Plant a low privet hedge behind the lawn so the pale cane stands out against dark leaves."""
    rng = Random(5)
    for i in range(-40, 41):
        tone = rng.uniform(0.7, 1.2)
        leaf = material("Privet", (0.05 * tone, 0.2 * tone, 0.04 * tone), (2, 2, 2), 0.02)
        height = d["fence_height"] * rng.uniform(0.9, 1.15)
        box("Hedge block", (i * 8, d["fence_distance"] + rng.uniform(-6, 6), height / 2), (14, 30, height), leaf, 4)


def _cane(d):
    """Push the cane into the lawn so the tape flag sits on the grass."""
    cane = material("Bamboo", (0.62, 0.5, 0.24), (0.3, 12, 6), 0.01)
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    r, length, below = d["stick_radius"], d["stick_length"], d["in_ground"]
    stick = beveled_cylinder("Cane", (0, 0, length / 2 - below), r, length, cane)
    (_, _), (_, _), (z0, z1) = mesh_bounds(stick)
    check_length("Cane tip below grass", round(-z0, 4), below)
    check_length("Cane top above grass", round(z1, 4), length - below)
    flag = beveled_cylinder("Flag", (0, 0, d["flag_height"] / 2), r + 0.06, d["flag_height"], tape)
    (_, _), (_, _), (f0, _) = mesh_bounds(flag)
    check_length("Flag at the grass", round(f0 + below, 4), below)
    print(f"Cane {length:g} cm, {below:g} cm in the lawn up to the flag; top {z1:g} cm above the grass")


def _wrap_length(d):
    """Return the tape needed once round the cane, plus the overlap."""
    return 2 * pi * d["stick_radius"] + d["tape_overlap"]


def _band_stretch(d):
    """Return the stretch of a doubled rubber band on the bare cane and over the thermometer plate."""
    r, w, t = d["stick_radius"], d["thermo_width"], d["thermo_thickness"]
    side = max(0.0, (w - 2 * r) / 2)
    around = pi * r + w + 2 * t + 2 * side
    free = 2 * d["band_flat"]
    return d["band_turns"] * 2 * pi * r / free, d["band_turns"] * around / free


def _thermometer(name, d, bulb_cm, rubber):
    """Hold one thermometer on the cane with its bulb at bulb_cm from the cane tip; return its lowest point."""
    r, w, t = d["stick_radius"], d["thermo_width"], d["thermo_thickness"]
    z_bulb = bulb_cm - d["in_ground"]
    bottom = z_bulb - d["thermo_below_bulb"]
    top = bottom + d["thermo_length"]
    y = -(r + t / 2)
    white = material("White scale", (0.9, 0.9, 0.85), (6, 6, 6), 0.002)
    red = material("Red spirit", (0.8, 0.05, 0.04), (20, 20, 20), 0.001, 0.3)
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    plate = box(f"{name} plate", (0, y, (top + bottom) / 2), (w, t, top - bottom), white, 0.08)
    box(f"{name} column", (0, y - t / 2 - 0.02, z_bulb + 6), (0.4, 0.06, 12), red, 0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=d["bulb_radius"], location=(0, y, z_bulb))
    bulb = bpy.context.object
    bulb.name = f"{name} bulb"
    bulb.data.materials.append(red)
    for k in range(1, 12):
        box("Tick", (w / 2 - 0.7, y - t / 2 - 0.02, z_bulb + 2 * k), (0.8 if k % 5 else 1.4, 0.04, 0.12), ink, 0)
    for row in d["band_rows"]:
        z = bottom + row
        box(f"{name} band front", (0, y - t / 2 - 0.1, z), (w + 0.4, 0.2, d["band_width"]), rubber, 0.05)
        beveled_cylinder(f"{name} band back", (0, 0, z), r + 0.1, d["band_width"], rubber)
    (_, _), (_, _), (z0, z1) = mesh_bounds(plate)
    check_length(f"{name} bottom", round(z0, 4), round(bottom, 4))
    check_length(f"{name} top", round(z1, 4), round(top, 4))
    if mesh_bounds(bulb)[2][0] <= d["grass_height"] + 0.3 and bulb_cm - d["in_ground"] < 10:
        raise ValueError(f"{name}: keep the bulb above the grass tips")
    if top > d["stick_length"] - d["in_ground"]:
        raise ValueError(f"{name}: the thermometer overhangs the cane top")
    print(f"{name}: bulb {z_bulb:g} cm above grass, plate {bottom:g} to {top:g} cm, bands at {d['band_rows']}")
    return mesh_bounds(bulb)[2][0]


def assemble() -> None:
    """Check both bulb heights on the cane and build the lawn, hedge and light for the opening view."""
    d = dimensions()
    if d["lower_bulb"] - d["in_ground"] <= d["grass_height"]:
        raise ValueError("Leave the lower bulb above the grass tips")
    needed = _wrap_length(d)
    if d["tape_length"] < needed:
        raise ValueError(f"Tape strip {d['tape_length']:g} cm is shorter than the {needed:.1f} cm needed to wrap")
    bare, held = _band_stretch(d)
    if bare <= 1 or held > 3:
        raise ValueError(f"Rubber band stretch {bare:.2f} bare and {held:.2f} over the plate is outside 1 to 3")
    print(f"Rubber band stretch: {bare:.2f} times on the bare cane, {held:.2f} times over the thermometer")
    _lawn(d)
    _fence(d)
    _cane(d)
    rubber = material("Violet rubber band", (0.36, 0.16, 0.62), (12, 12, 12), 0.01)
    low = _thermometer("Lower thermometer", d, d["lower_bulb"], rubber)
    high = _thermometer("Upper thermometer", d, d["upper_bulb"], rubber)
    gap = d["upper_bulb"] - d["lower_bulb"]
    print(
        f"Bulb heights above grass: {d['lower_bulb'] - d['in_ground']:g} cm and {d['upper_bulb'] - d['in_ground']:g} cm"
    )
    print(
        f"Distance between bulbs {gap:g} cm; lowest bulb surface {low:.2f} cm over the ground, grass tips {d['grass_height']:g} cm"
    )
    print(
        f"Tape needs {needed:.1f} cm to wrap, strip is {d['tape_length']:g} cm; upper bulb surface {high:.1f} cm over the ground"
    )
    light((-150, -260, 300), (0, 0, 60), 900000, 200)
    light((220, -120, 200), (0, 0, 80), 500000, 160)
