"""Build the bottle with three taped holes on its stool and check where the three jets land.

Purpose: Check the hole heights, the tape cover, the fill line, the stand height and the landing order of the jets.
Scope: Work in centimetres from the prepared geometry. Treat each jet as ideal: it leaves the hole horizontally
    and radially at the speed of a free fall through the water depth above it, then falls freely to the paving.
    Ignore hole losses, burrs, surface tension and air drag. The view freezes the start with the holes taped.
Usage: Run make model bottle-jets or make render bottle-jets from the project root.
Outputs: Print the reaches, gaps and crossings and leave the taped bottle on the stool in the shared Blender studio.
Failure: Reject holes off the straight wall, tape that misses a hole, a stand too low for the bottom jet to land
    furthest, jets that meet in the air or a reach beyond the tape measure.
Used by: The studio for the bottle jets card and the chapter preview.
"""

from itertools import pairwise
from math import cos, sin, sqrt, tau

import bpy
from liquids import clear_wall, liquid
from studio import box, dimensions, material

SIDES = 96


def _lathe(name, origin, profile, finish, *, caps=(False, False)):
    """Sweep section rings around a vertical axis and optionally close the ends."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (a + i, a + (i + 1) % SIDES, a + (i + 1) % SIDES + SIDES, a + i + SIDES)
        for a in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if caps[0]:
        faces.append(tuple(reversed(range(SIDES))))
    if caps[1]:
        faces.append(tuple(range(len(vertices) - SIDES, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = origin
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _patch(name, origin, radius, angles, heights, finish):
    """Lay a thin patch on the bottle wall; angles run from the front and grow to the right of a viewer in front."""
    start, end = angles
    turns = [start + (end - start) * k / 12 for k in range(13)]
    vertices = [
        (origin[0] + radius * sin(a), origin[1] - radius * cos(a), origin[2] + z) for z in heights for a in turns
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [(k, k + 1, k + 14, k + 13) for k in range(12)])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)


def _reach(depth, drop):
    """Return the horizontal travel of an ideal jet from its hole to the landing plane."""
    return 2 * sqrt(max(depth, 0) * drop)


def _check_holes(d):
    """Keep the holes, fill line and tape on the straight wall; return the angle of each hole."""
    r, holes = d["bottle_radius"], d["holes"]
    if not d["wall_from"] < holes[0] < holes[1] < holes[2] < d["fill"] < d["wall_to"]:
        raise ValueError("Holes and fill line must rise in order on the straight wall")
    tape_top = d["tape_from"] + d["tape_length"] - 2 * d["tape_tab"]
    margin_z = min(holes[0] - d["tape_from"], tape_top - holes[2]) - d["hole_diameter"] / 2
    margin_side = d["tape_width"] / 2 - d["hole_shift"] - d["hole_diameter"] / 2
    if margin_z < 1 or margin_side < 1 or tape_top >= d["fill"]:
        raise ValueError("One tape strip must cover all three holes with 1 cm to spare and stay below the line")
    if min(d["mark"]) <= d["tape_width"] / 2:
        raise ValueError("The water mark must stay clear of the tape")
    print(f"Tape covers the holes with {margin_z:.1f} cm above and below and {margin_side:.1f} cm at the sides")
    return [(i - 1) * d["hole_shift"] / r for i in range(3)]


def _check_jets(d, angles):
    """Check the landing order while the level falls, the crossings and the reach on the tape measure."""
    r, holes, stand, fill = d["bottle_radius"], d["holes"], d["stand"], d["fill"]
    for low, high in pairwise(holes):
        # reach² ∝ (fill − h)(stand + h), so the lower hole wins exactly when stand > fill − low − high.
        if stand <= fill - low - high:
            raise ValueError("The stand must be taller for the lower jet to land further")
    for level in (fill, fill - 1, fill - 2):
        reach = [_reach(level - h, stand + h) for h in holes]
        if not reach[0] > reach[1] > reach[2]:
            raise ValueError(f"Bottom jet must land furthest at a {level:g} cm level")
    reach = [_reach(fill - h, stand + h) for h in holes]
    gaps = [reach[0] - reach[1], reach[1] - reach[2]]
    if min(gaps) < d["min_gap"]:
        raise ValueError("Neighbouring jets must land at least min_gap apart")
    centre = d["inset"] + r
    forward = [(r + x) * cos(a) - centre for x, a in zip(reach, angles, strict=True)]
    side = [(r + x) * sin(a) for x, a in zip(reach, angles, strict=True)]
    if max(forward) + 5 > d["measure_length"]:
        raise ValueError("The tape measure must reach past the furthest jet")
    for i, j in ((0, 1), (0, 2), (1, 2)):
        crossing = 2 * sqrt((fill - holes[i]) * (fill - holes[j]))
        apart = 2 * (r + crossing) * sin(abs(angles[i] - angles[j]) / 2)
        if apart < d["min_crossing"]:
            raise ValueError("Jets must pass each other with min_crossing between them")
        print(f"Jets {i + 1} and {j + 1} pass {crossing:.1f} cm from the wall, {apart:.1f} cm apart")
    # Height of each jet above the seat when it passes the front edge of the stool.
    clear = min(h - d["inset"] ** 2 / (4 * (fill - h)) for h in holes)
    if clear <= 1:
        raise ValueError("Every jet must clear the front edge of the stool")
    print(f"Lowest jet passes {clear:.1f} cm above the seat edge")
    for h, x, f, s in zip(holes, reach, forward, side, strict=True):
        print(
            f"Hole {h:g} cm: depth {fill - h:g} cm, fall {stand + h:g} cm, reach {x:.1f} cm, mark {f:.1f} cm, side {s:+.1f} cm"
        )
    print(f"Gaps bottom-middle {gaps[0]:.1f} cm, middle-top {gaps[1]:.1f} cm")
    ground = [_reach(fill - h, h) for h in holes]
    print("Bottle on the ground: " + ", ".join(f"{x:.1f}" for x in ground) + " cm from the wall")


def _stool(d):
    """Stand a plastic stool with its front edge on the zero line."""
    s, t, leg, h = d["seat"], d["seat_thickness"], d["leg"], d["stand"]
    plastic = material("Green stool", (0.13, 0.5, 0.28), (6, 6, 6), 0.002, 0.4)
    box("Seat", (0, s / 2, h - t / 2), (s, s, t), plastic, 0.8)
    for x in (-s / 2 + leg / 2, s / 2 - leg / 2):
        for y in (leg / 2, s - leg / 2):
            box("Leg", (x, y, (h - t) / 2), (leg, leg, h - t), plastic, 0.4)


def _bottle(d, angles):
    """Stand the clear bottle at the front of the seat with water to the line and tape over the holes."""
    r, wall, z0 = d["bottle_radius"], d["wall"], d["stand"]
    origin = (0, d["inset"] + r, z0)
    outer = [(3.2, 0), (4.2, 0.6), (r, d["wall_from"]), (r, d["wall_to"]), (4.2, 24), (2.6, 28), (1.4, 29.4)]
    outer.append((1.4, d["bottle_height"]))
    inner = [(rr - wall, z + wall) for rr, z in outer]
    pet = material("PET", (0.85, 0.95, 1.0), (1, 1, 1), 0, 0.08)
    clear_wall(pet)
    _lathe("Bottle", origin, [*outer, *reversed(inner)], pet, caps=(True, False))
    water = material("Water", (0.02, 0.2, 0.55), (1, 1, 1), 0, 0.12)
    liquid(water, (0.42, 0.76, 0.98), ripple=0, transmission=0.4)
    inside = [(3.0, wall + 0.05), (4.15, 0.65), (r - wall - 0.01, d["wall_from"]), (r - wall - 0.01, d["fill"])]
    _lathe("Water to the line", origin, inside, water, caps=(True, True))
    ink = material("Marker ink", (0.02, 0.03, 0.05), (10, 10, 10), 0)
    _patch("Water mark", origin, r + 0.01, [-k / r for k in d["mark"]], (d["fill"] - 0.12, d["fill"] + 0.12), ink)
    tape = material("Packing tape", (1.0, 0.72, 0.1), (16, 16, 16), 0.004)
    half = d["tape_width"] / 2 / r
    top = d["tape_from"] + d["tape_length"] - 2 * d["tape_tab"]
    rows = [d["tape_from"] + (top - d["tape_from"]) * k / 8 for k in range(9)]
    vertices = []
    for z in rows:
        for k in range(9):
            a = -half + 2 * half * k / 8
            vertices.append((origin[0] + (r + 0.02) * sin(a), origin[1] - (r + 0.02) * cos(a), z0 + z))
    faces = [(9 * i + k, 9 * i + k + 1, 9 * i + k + 10, 9 * i + k + 9) for i in range(8) for k in range(8)]
    mesh = bpy.data.meshes.new("Tape strip")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Tape strip", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(tape)
    tab_y = origin[1] - r - 0.25
    box("Folded tab", (0, tab_y, z0 + top + d["tape_tab"] / 2), (d["tape_width"], 0.3, d["tape_tab"]), tape, 0.05)
    for a, h in zip(angles, d["holes"], strict=True):
        print(f"Hole {h:g} cm sits {r * a:+.1f} cm sideways under the tape")


def _ground(d):
    """Lay dry paving, the tape measure from the stool and three spare caps."""
    t = d["tile"]
    stone = material("Dry paving", (0.62, 0.59, 0.53), (9, 9, 14), 0.03)
    for i in range(-3, 3):
        for j in range(-4, 2):
            box("Paving slab", (t * i + t / 2, t * j + t / 2, -1.5), (t - 0.6, t - 0.6, 3), stone, 0.3)
    length = d["measure_length"]
    yellow = material("Measuring tape", (0.98, 0.78, 0.1), (20, 20, 20), 0.003, 0.4)
    ink = material("Scale ink", (0.02, 0.02, 0.02), (10, 10, 10), 0.001)
    box("Tape measure", (0, -length / 2, 0.05), (1.9, length, 0.1), yellow, 0.02)
    for cm in range(0, int(length) + 1, 10):
        box("Tick", (-0.45 if cm % 50 else 0, -cm, 0.11), (1.0 if cm % 50 else 1.9, 0.25, 0.02), ink, 0)
    colours = [(0.8, 0.1, 0.08), (0.1, 0.45, 0.85), (0.15, 0.6, 0.2)]
    for k, colour in enumerate(colours):
        cap = material(f"Plastic cap {k + 1}", colour, (8, 8, 8), 0.002, 0.35)
        _lathe(
            "Cap",
            (16 + 5 * k, -34 - 3 * (k % 2), 0),
            [(d["cap_radius"], 0), (d["cap_radius"], d["cap_height"])],
            cap,
            caps=(True, True),
        )


def _sunlight():
    """Light the paving like a clear day outdoors, from behind the viewer's left shoulder."""
    bpy.ops.object.light_add(type="SUN", location=(-120, -90, 190))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.2
    sun.data.angle = 0.06
    sun.data.color = (1, 0.95, 0.86)


def assemble() -> None:
    """Check the holes and jets, then keep the taped, filled bottle for the opening view."""
    d = dimensions()
    angles = _check_holes(d)
    _check_jets(d, angles)
    _stool(d)
    _bottle(d, angles)
    _ground(d)
    _sunlight()
