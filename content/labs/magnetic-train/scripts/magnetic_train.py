"""Build two rolling wooden carriages with pole-labelled magnet cases and check their clearance.

Purpose: Give the studio the assembled test fixture and verify the same setup at all three pole orientations.
Scope: Read centimetres from the isolated lab settings, build the carriages and cases, and measure wheel
    clearances, case spacing and support from the finished geometry. The pose does not simulate movement.
Usage: Run make model magnetic-train or make render magnetic-train from the repository root.
Outputs: Add the carriages with mounted cases, labels and tape and report the tested gaps and overhang.
Failure: Reject wheel intersections, unsupported case positions and misaligned poles before publishing the model.
Used by: The shared Blender studio for chapter previews and the illustrated lab card.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, depth, finish, bevel):
    """Make a finished wheel, hub or axle with its axis across the wagon."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=radius, depth=depth, location=location, rotation=(pi / 2, 0, 0)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    rounds = part.modifiers.new("Rounded edges", "BEVEL")
    rounds.width = bevel
    rounds.segments = 6
    return part


def _bounds(part):
    """Return world-space limits from the evaluated object."""
    measured = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [measured.matrix_world @ Vector(vertex) for vertex in measured.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _wagon(d, side, deck_finish, rubber, hub, tape, pole_finishes, text_finish):
    """Build the rolling chassis and one tape-mounted two-colour case."""
    length, width, thickness = (d[key] for key in ("deck_length", "deck_width", "deck_thickness"))
    overhang = d["overhang"]
    case_length, case_width, case_height = (d[key] for key in ("magnet_length", "magnet_width", "magnet_height"))
    half = case_length / 2
    radius = d["wheel_radius"]
    axle_y = width / 2 + d["wheel_clearance"] + d["wheel_width"] / 2
    wagon_x = side * (length / 2 + overhang + d["case_gap"] / 2)
    magnet_x = side * (half + d["case_gap"] / 2)
    underside = radius + 0.22
    deck_top = underside + thickness
    deck = box(
        "Wooden wagon deck", (wagon_x, 0, underside + thickness / 2), (length, width, thickness), deck_finish, 0.17
    )
    wheels = []
    for axle in (-1, 1):
        x = wagon_x + axle * d["axle_spacing"] / 2
        _cylinder("Axle", (x, 0, radius), d["axle_radius"], 2 * axle_y, hub, 0.025)
        box("Axle housing", (x, 0, radius + 0.04), (0.82, width - 0.4, 0.45), deck_finish, 0.08)
        for end in (-1, 1):
            y = end * axle_y
            wheels.append(_cylinder("Rolling wheel", (x, y, radius), radius, d["wheel_width"], rubber, 0.07))
            _cylinder("Wooden hub", (x, y + end * d["wheel_width"] / 2, radius), radius * 0.47, 0.08, hub, 0.025)

    poles = {}
    for case_side, position in ((-side, "inner"), (side, "outer")):
        x = magnet_x + case_side * half / 2
        shell = box(
            "Colour on sealed case",
            (x, 0, deck_top + case_height / 2),
            (half, case_width, case_height),
            pole_finishes["N"],
            0.07,
        )
        bpy.ops.object.text_add(location=(x + case_side * 0.35, 0, deck_top + case_height + 0.012))
        label = bpy.context.object
        label.name = "Pole marking"
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = 0.53
        label.data.materials.append(text_finish)
        poles[position] = (shell, label)

    # The strip crosses the case and grips the deck on both sides.
    tape_width = d["tape_width"]
    box(
        "Paper tape across case",
        (magnet_x, 0, deck_top + case_height + 0.016),
        (tape_width, case_width, 0.032),
        tape,
        0.008,
    )
    reach = (width - case_width) / 2
    for side_y in (-1, 1):
        box(
            "Paper tape down case",
            (magnet_x, side_y * (case_width / 2 + 0.015), deck_top + case_height / 2),
            (tape_width, 0.03, case_height),
            tape,
            0.008,
        )
        box(
            "Tape grip on deck",
            (magnet_x, side_y * (case_width / 2 + reach / 2), deck_top + 0.016),
            (tape_width, reach, 0.032),
            tape,
            0.008,
        )
    return deck, wheels, poles


def _check_fit(d, left, right, finishes):
    """Verify all pole orientations fit the same wheel and case positions."""
    for deck, wheels, _ in (left, right):
        side_width = _bounds(deck)[1][1]
        for wheel in wheels:
            _, (start, end), (bottom, _) = _bounds(wheel)
            clearance = min(abs(start), abs(end)) - side_width
            if not isclose(bottom, 0, abs_tol=0.0001) or not isclose(clearance, d["wheel_clearance"], abs_tol=0.0001):
                raise ValueError("Each wheel must contact the floor and clear the carriage's side")
    for pair in ("NS", "SS", "NN"):
        casings = []
        for wagon_id, (wagon, facing) in enumerate(zip((left, right), pair)):
            deck, _, poles = wagon
            for position, (case, label) in poles.items():
                pole = facing if position == "inner" else ("S" if facing == "N" else "N")
                case.data.materials[0] = finishes[pole]
                label.data.body = pole
            inner, _ = poles["inner"]
            outer, _ = poles["outer"]
            inner_bounds = _bounds(inner)
            outer_bounds = _bounds(outer)
            deck_bounds = _bounds(deck)
            end_id = 1 - wagon_id
            overhang = abs(inner_bounds[0][end_id] - deck_bounds[0][end_id])
            if not isclose(overhang, d["overhang"], abs_tol=0.0001):
                raise ValueError("The facing pole must extend beyond the deck")
            if outer_bounds[0][1] > deck_bounds[0][1] or outer_bounds[0][0] < deck_bounds[0][0]:
                raise ValueError("The far pole must rest on the deck")
            if not isclose(inner_bounds[2][0], deck_bounds[2][1], abs_tol=0.0001):
                raise ValueError("The case must sit flush on the deck")
            casings.append(inner_bounds)
        a, b = casings
        gap = b[0][0] - a[0][1]
        if not isclose(gap, d["case_gap"], abs_tol=0.0001) or a[1:] != b[1:]:
            raise ValueError("The poles must face each other at the same height and measured gap")
        print(f"Carriages {pair[0]}–{pair[1]}: {gap:.2f} cm case gap, {overhang:.2f} cm case overhang")
    print(f"Eight wheels clear decks by {d['wheel_clearance']:.2f} cm and contact the floor")


def assemble() -> None:
    """Assemble two carriages on the floor and leave north facing north in the render."""
    d = dimensions()
    maple = material("Maple carriage decks", (0.58, 0.33, 0.13), (0.5, 6, 8), 0.012)
    rubber = material("Graphite soft wheels", (0.038, 0.052, 0.06), (10, 10, 10), 0.006)
    hub = material("Pale beech hubs", (0.67, 0.51, 0.31), (11, 0.7, 11), 0.008)
    tape = material("Paper masking tape", (0.84, 0.71, 0.44), (25, 25, 25), 0.003)
    cream = material("Pole lettering", (0.99, 0.95, 0.82), (22, 22, 22), 0.002)
    finish = {
        "N": material("Red end of sealed case", (0.7, 0.039, 0.033), (25, 25, 25), 0.004, 0.32),
        "S": material("Blue end of sealed case", (0.05, 0.33, 0.55), (25, 25, 25), 0.004, 0.32),
    }
    left, right = [_wagon(d, side, maple, rubber, hub, tape, finish, cream) for side in (-1, 1)]
    _check_fit(d, left, right, finish)
    floor = material("Cool grey painted wood", (0.42, 0.52, 0.57), (0.4, 7, 5), 0.008)
    box("Hard level floor", (0, 0, -0.5), (110, 110, 1), floor, 0.08)
    light((-12, -16, 20), (0, 0, 2), 3000, 15)
    light((10, 8, 15), (0, 0, 2), 1500, 11)
