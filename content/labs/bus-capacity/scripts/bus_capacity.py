"""Assemble an open-top card bus with six traced seats.

Purpose: Show a folded toy bus carrying two passenger cards away from ten waiting ones.
Scope: Dimensions in centimetres come from out/geometry.json. The scene uses the same
    single-piece net, folded corners, printed windows and loose tiles as the cutting sheet.
Usage: Run make model bus-capacity or make render bus-capacity from the project root.
Outputs: Add the table, bus, marked tiles and lights to the studio scene. Print the fit
    of the cutting sheet and the minimum clearance of the loaded seating plans.
Failure: Raise ValueError when the net and tiles do not fit the sheet, the tabs meet
    or a card lacks floor support.
Used by: tools/studio.py for standalone and collected editions.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _check_fit(d: dict, floor, positions: list[tuple], cards: list) -> None:
    """Check that the cutting sheet and seating plans preserve material and clearance."""
    length, width, wall = d["floor_length"], d["floor_width"], d["wall_height"]
    side, pitch = d["square"], d["seat_pitch"]
    across, along = d["sheet"]
    net = (length + 2 * wall, width + 2 * wall)
    if net[0] > along or net[1] + 2 * side > across or 7 * side > along:
        raise ValueError("The net and two columns of seven tiles must fit the sheet")
    if 2 * wall >= width or side >= pitch:
        raise ValueError("Keep the tabs and the seats separate")
    print(f"Net {net[0]:.1f} x {net[1]:.1f} cm, {across - net[1] - 2 * side:.1f} cm left beside the tiles")
    deck = floor.location.z + floor.dimensions.z / 2
    for limit in [1, 3, 5, *d["seats"]]:
        clearances = []
        for card, (x, y) in zip(cards[:limit], positions):
            card.location = (x, y, deck + d["card_thickness"] / 2)
            half_x, half_y, half_z = card.dimensions / 2
            if not isclose(card.location.z - half_z, deck, abs_tol=1e-5):
                raise ValueError("Passengers must rest on the bus floor")
            clearances.append(min(length / 2 - abs(x) - half_x, width / 2 - abs(y) - half_y))
        for i, card in enumerate(cards[:limit]):
            for other in cards[i + 1 : limit]:
                dx, dy, _ = card.location - other.location
                if abs(dx) < side and abs(dy) < side:
                    raise ValueError("Passengers overlap")
        if min(clearances) <= d["card_thickness"]:
            raise ValueError("A passenger touches a wall or a tab")
        print(f"{limit} seats: minimum margin {min(clearances):.2f} cm, floor at {deck:.3f} cm")


def _disc(name, center, radius, colour, *, upright=False):
    """Draw a flat circle of pencil colour on a side wall or loose tile."""
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=radius, fill_type="NGON", location=center)
    mark = bpy.context.object
    mark.name = name
    mark.data.materials.append(colour)
    if upright:
        mark.rotation_euler.x = pi / 2


def _stop(x: float, y: float, label: str, card, d: dict, ink) -> None:
    """Lay a lettered stop on the table."""
    t = d["card_thickness"]
    card.location = (x, y, t / 2)
    bpy.ops.object.text_add(location=(x, y - 0.1, t + 0.002))
    letter = bpy.context.object.data
    letter.body, letter.align_x, letter.align_y, letter.size = label, "CENTER", "CENTER", 2.3
    letter.materials.append(ink)


def _face(card, d: dict, yellow, ink) -> None:
    """Draw a smiling face on one tile."""
    x, y, z = card.location
    z += d["card_thickness"] / 2
    _disc("Face", (x, y, z + 0.002), 0.94, yellow)
    for offset in (-0.33, 0.33):
        _disc("Eye", (x + offset, y + 0.23, z + 0.008), 0.11, ink)
    _disc("Smile", (x, y - 0.15, z + 0.004), 0.46, ink)
    _disc("Cheeks", (x, y + 0.03, z + 0.006), 0.47, yellow)


def _body(d: dict, kraft, sheet, glass, ink, white) -> None:
    """Fold up the walls with the printed sheet outside and the tabs inside the ends."""
    t, pitch = d["card_thickness"], d["seat_pitch"]
    length, width, wall = d["floor_length"], d["floor_width"], d["wall_height"]
    for sign in (-1, 1):
        y = sign * (width + t) / 2
        box("Side wall", (0, y, wall / 2), (length, t, wall), kraft, 0)
        skin = y + sign * t / 2
        box("Printed side", (0, skin + sign * 0.004, wall / 2), (length, 0.008, wall), sheet, 0)
        for x in (-pitch, 0, pitch):
            box("Printed window", (x, skin + sign * 0.01, 1.77), (3.2, 0.004, 0.85), glass, 0)
        for x in (-pitch, pitch):
            _disc("Printed wheel", (x, skin + sign * 0.013, 0.62), 0.55, ink, upright=True)
            _disc("Printed hub", (x, skin + sign * 0.016, 0.62), 0.22, white, upright=True)
    for sign in (-1, 1):
        x = sign * (length + t) / 2
        box("End wall", (x, 0, wall / 2), (t, width + 2 * t, wall), kraft, 0)
        skin = x + sign * t / 2
        box("Printed end", (skin + sign * 0.004, 0, wall / 2), (0.008, width + 2 * t, wall), sheet, 0)
        box("Printed windscreen", (skin + sign * 0.01, 0, 1.4), (0.004, 5.2, 1.15), glass, 0)
        for y in (-(width - wall) / 2, (width - wall) / 2):
            box("Folded corner tab", (x - sign * t, y, wall / 2), (t, wall, wall), kraft, 0)


def assemble() -> None:
    """Stage the first two-seat trip on the tabletop, so the picture does not tell the trip count."""
    d = dimensions()
    t, side, pitch, row = d["card_thickness"], d["square"], d["seat_pitch"], d["seat_row"]
    if d["passengers"] != 12 or d["seats"] != [2, 4, 6]:
        raise ValueError("The scene shows twelve riders in the two-seat trial")
    kraft = material("Cereal carton", (0.53, 0.32, 0.15), (16, 16, 16), 0.007)
    paper = material("White paper on carton", (0.88, 0.85, 0.76), (16, 16, 16), 0.006)
    sheet = material("Yellow paper print", (0.95, 0.66, 0.16), (12, 12, 12), 0.003)
    glass = material("Pale blue paper print", (0.42, 0.68, 0.86), (12, 12, 12), 0.003)
    seat = material("Green pencil on paper", (0.42, 0.66, 0.47), (12, 12, 12), 0.003)
    yellow = material("Ochre pencil", (0.95, 0.48, 0.06), (12, 12, 12), 0.003)
    ink = material("Graphite", (0.036, 0.047, 0.055), (14, 14, 14), 0.004)
    floor = box("Base of folded net", (0, 0, t / 2), (d["floor_length"], d["floor_width"], t), kraft, 0)
    _body(d, kraft, sheet, glass, ink, paper)
    seats = [(x, y) for x in (pitch, 0, -pitch) for y in (row, -row)]
    for x, y in seats:
        box("Traced seat", (x, y, t + 0.001), (side + 0.08, side + 0.08, 0.002), seat, 0)
    cards = [box("Loose tile", (0, 0, 0), (side, side, t), paper, 0) for _ in range(d["passengers"] + 2)]
    _check_fit(d, floor, seats, cards)
    for i, card in enumerate(cards[:12]):
        if i < 2:
            card.location = (*seats[i], 1.5 * t + 0.002)
        else:
            card.location = (-13.6 - 2.8 * ((i - 2) % 2), 3.2 - 2.8 * ((i - 2) // 2), t / 2)
        _face(card, d, yellow, ink)
    _stop(-13.6, 6.1, "A", cards[12], d, ink)
    _stop(13.2, 3.0, "B", cards[13], d, ink)
    table = material("Blue tabletop", (0.034, 0.17, 0.22), (1, 12, 12), 0.012)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    light((-24, -12, 22), (0, 0, 0), 7800, 14)
    light((24, 16, 28), (0, 0, 0), 4100, 25)
