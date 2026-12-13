"""Assemble an open-top card bus with six notched passenger windows.

Purpose: Show a folded toy bus carrying four passenger cards between two stops.
Scope: Dimensions in centimetres come from out/geometry.json. The scene uses the same
    single-piece net, folded corners, marked wheels and loose tiles as the picture guide.
Usage: Run make model bus-capacity or make render bus-capacity from the project root.
Outputs: Add the table, bus, marked tiles and lights to the studio scene. Print the fit
    of the card net and the minimum clearance of the loaded seating plans.
Failure: Raise ValueError when the net or tiles do not fit A4, the windows cross
    the long sides or a card lacks floor support.
Used by: tools/studio.py for standalone and collected editions.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _check_fit(d: dict, floor, positions: list[tuple], cards: list) -> None:
    """Check that the A4 net and seating plans preserve material and clearance."""
    length, width, wall = d["floor_length"], d["floor_width"], d["wall_height"]
    side, pitch, pane = d["square"], d["seat_pitch"], d["window_width"]
    if length + 2 * wall > 29.7 or width + 2 * wall + 2 * side > 21 or 7 * side > 29.7:
        raise ValueError("The net and two rows of seven tiles must fit A4")
    if 2 * wall >= width or pitch + pane / 2 >= length / 2 or not side < pane < pitch:
        raise ValueError("Keep the tabs separate and the windows between the fold lines")
    if not 0 < d["window_depth"] < wall:
        raise ValueError("A strip of card must remain under each window")
    deck = floor.location.z + floor.dimensions.z / 2
    for limit in [*d["seats"], 5]:
        if not 0 < limit <= len(positions) or limit > len(cards):
            raise ValueError("One window is needed per rider")
        clearances = []
        for card, (x, y) in zip(cards[:limit], positions):
            card.location = (x, y, deck + d["card_thickness"] / 2)
            half_x, half_y, half_z = card.dimensions / 2
            if not isclose(card.location.z - half_z, deck, abs_tol=1e-5):
                raise ValueError("Passengers must rest on the bus floor")
            clearances.append(min(length / 2 - abs(x) - half_x, width / 2 - abs(y) - half_y, pane / 2 - half_x))
        for i, card in enumerate(cards[:limit]):
            for other in cards[i + 1 : limit]:
                dx, dy, _ = card.location - other.location
                if abs(dx) < side and abs(dy) < side:
                    raise ValueError("Passengers overlap")
        if min(clearances) <= 0:
            raise ValueError("A passenger extends outside its window or floor")
        print(f"{limit} seats: minimum margin {min(clearances):.2f} cm, floor at {deck:.3f} cm")


def _disc(name, center, radius, colour, *, upright=False):
    """Draw a flat circle of pencil colour on a side wall or loose tile."""
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=radius, fill_type="NGON", location=center)
    mark = bpy.context.object
    mark.name = name
    mark.data.materials.append(colour)
    if upright:
        mark.rotation_euler.x = pi / 2


def assemble() -> None:
    """Fold up the walls and stage a four-seat trip on the tabletop."""
    d = dimensions()
    t, side = d["card_thickness"], d["square"]
    length, width, wall = d["floor_length"], d["floor_width"], d["wall_height"]
    pitch, pane, notch = d["seat_pitch"], d["window_width"], d["window_depth"]
    if d["passengers"] != 12 or d["seats"] != [2, 4, 6]:
        raise ValueError("The scene shows twelve riders in the four-seat trial")
    kraft = material("Cereal carton", (0.53, 0.32, 0.15), (16, 16, 16), 0.007)
    paper = material("Unprinted carton", (0.88, 0.79, 0.61), (16, 16, 16), 0.006)
    yellow = material("Ochre pencil", (0.95, 0.48, 0.06), (12, 12, 12), 0.003)
    ink = material("Graphite", (0.036, 0.047, 0.055), (14, 14, 14), 0.004)
    teal = material("Teal pencil", (0.012, 0.29, 0.29), (12, 12, 12), 0.004)
    floor = box("Base of folded net", (0, 0, t / 2), (length, width, t), kraft, 0)
    edges = [-length / 2, *[x + offset for x in (-pitch, 0, pitch) for offset in (-pane / 2, pane / 2)], length / 2]
    for sign in (-1, 1):
        y = sign * (width + t) / 2
        sill = wall - notch
        box("Sill", (0, y, sill / 2), (length, t, sill), kraft, 0)
        for left, right in zip(edges[::2], edges[1::2]):
            box("Window post", ((left + right) / 2, y, sill + notch / 2), (right - left, t, notch), kraft, 0)
        for x in (-pitch, pitch):
            _disc("Drawn wheel", (x, y + sign * (t / 2 + 0.002), 0.85), 0.72, ink, upright=True)
            _disc("Pencil hub", (x, y + sign * (t / 2 + 0.004), 0.85), 0.24, paper, upright=True)
        box("Pencil stripe", (0, y + sign * (t / 2 + 0.002), 1.70), (length - 0.25, 0.003, 0.23), teal, 0)
    for sign in (-1, 1):
        x = sign * (length + t) / 2
        box("End wall", (x, 0, wall / 2), (t, width + 2 * t, wall), kraft, 0)
        for y in (-(width - wall) / 2, (width - wall) / 2):
            box("Folded corner tab", (x - sign * t, y, wall / 2), (t, wall, wall), kraft, 0)
    front = length / 2 + t
    box("Drawn windscreen", (front + 0.002, 0, 2.43), (0.003, width - 1.1, 1.23), teal, 0)
    for y in (-2.85, 2.85):
        box("Drawn headlight", (front + 0.002, y, 0.64), (0.003, 0.83, 0.32), yellow, 0)

    seats = [(x, y) for x in (-pitch, 0, pitch) for y in (-width / 4, width / 4)]
    cards = [box("Loose tile", (0, 0, 0), (side, side, t), paper, 0) for _ in range(d["passengers"] + 2)]
    _check_fit(d, floor, seats, cards)
    for i, card in enumerate(cards[:12]):
        if i < 4:
            card.location = (*seats[i], 1.5 * t)
        else:
            card.location = ((-1 if i < 8 else 1) * (10.8 + 2.75 * (i % 2)), 1.4 - 2.75 * (i // 2 % 2), t / 2)
        x, y, z = card.location
        z += t / 2
        _disc("Face", (x, y, z + 0.002), 0.94, yellow)
        for offset in (-0.33, 0.33):
            _disc("Eye", (x + offset, y + 0.23, z + 0.008), 0.11, ink)
        _disc("Smile", (x, y - 0.15, z + 0.004), 0.46, ink)
        _disc("Cheeks", (x, y + 0.03, z + 0.006), 0.47, yellow)
    for card, x, label in zip(cards[12:], (-12.15, 12.15), "AB"):
        card.location = (x, 4.0, t / 2)
        bpy.ops.object.text_add(location=(x, 4.0, t + 0.001))
        letter = bpy.context.object.data
        letter.body, letter.align_x, letter.align_y, letter.size = label, "CENTER", "CENTER", 2.8
        letter.materials.append(ink)
    table = material("Blue tabletop", (0.034, 0.17, 0.22), (1, 12, 12), 0.012)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    light((-24, -12, 22), (0, 0, 0), 7800, 14)
    light((24, 16, 28), (0, 0, 0), 4100, 25)
