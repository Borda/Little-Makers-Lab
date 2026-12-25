"""Assemble the tabletop wildlife-crossing map and check trail continuity.

Purpose: Measure how many paired trail entries a paper crossing can join at each of three sites.
Scope: Read centimetres from the prepared geometry. Draw the visible ends of each trail on the two sides of the
    paper motorway and keep the crossing fixed in size. Fold the crossing from one strip into a closed loop with two
    ramps and stand a card deer on it. The pieces signify separation and connectivity.
Usage: Run make model wildlife-bridge or make render wildlife-bridge from the repository root.
Outputs: Populate the Blender studio scene with the map stack, labels and bridge. Print counts for A, B and C
    and for two narrow flat bridges.
Failure: Raise an error if the road does not span the map, if the bridge does not close or overhangs, if the deer
    does not fit on the deck or if trail counts change.
Used by: The shared Blender studio when building the wildlife crossing lab.
"""

from math import atan2, degrees, isclose, sqrt

import bpy
from studio import box, dimensions, light, material


def _stroke(name, points, ink):
    """Draw a connected coloured-pencil line over one paper surface."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.085
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)


# The deer in profile, x to its nose and z up from its feet, in centimetres for a height of 4 cm.
DEER = (
    ((0.6, 0), (0.7, 1.2), (0.4, 1.7), (0.42, 2.15), (0.15, 2.5), (0.6, 2.5), (1.9, 2.42), (2.3, 2.85), (2.42, 3.15))
    + ((2.0, 3.3), (1.75, 3.75), (1.95, 3.9), (2.15, 3.55), (2.42, 3.42), (2.4, 4.0), (2.65, 4.0), (2.68, 3.35))
    + ((2.95, 3.25), (3.5, 2.95), (3.4, 2.72), (2.92, 2.7), (2.78, 2.15), (2.55, 1.5), (2.6, 0), (2.2, 0))
    + ((2.12, 1.3), (1.1, 1.4), (1.0, 0))
)


def _sheet(name, outline, spread, finish) -> bpy.types.Object:
    """Give a flat outline in x and z its thickness or width along y."""
    n = len(outline)
    points = [(x, y, z) for y in spread for x, z in outline]
    faces = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))]
    faces += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    return part


def _bridge(d: dict, place: tuple, finish) -> float:
    """Fold the strip into a loop turned with its open side to the reader and return the height of the deck."""
    half, deck, card = d["bridge_length"] / 2, d["bridge_deck"] / 2, d["card_thickness"]
    lean = half - deck
    if not 0 < lean < d["bridge_ramp"]:
        raise ValueError("Both ramps must reach from the ends of the base to the deck")
    high = sqrt(d["bridge_ramp"] ** 2 - lean**2)
    if d["bridge_tab"] >= half:
        raise ValueError("The glued tab must lie flat on the base inside the bridge")
    strip = d["bridge_length"] + 2 * d["bridge_ramp"] + d["bridge_deck"] + d["bridge_tab"]
    if strip + d["deer_height"] > d["sheet_width"]:
        raise ValueError("The strip and the deer must fit side by side on the card")
    side = card * d["bridge_ramp"] / high
    outer = [(-half, 0), (half, 0), (deck, high), (-deck, high)]
    low, top = half - 2 * side, deck - side / 2
    inner = [(-low, card), (low, card), (top, high - card), (-top, high - card)]
    spread = (-d["bridge_width"] / 2, d["bridge_width"] / 2)
    for i, name in enumerate(("Base", "Near ramp", "Deck", "Far ramp")):
        j = (i + 1) % 4
        _sheet(f"Bridge {name.lower()}", [outer[i], outer[j], inner[j], inner[i]], spread, finish).location = place
    print(f"Bridge: strip {strip:g} cm, deck {high:.2f} cm high, ramps {degrees(atan2(high, lean)):.0f} degrees")
    return high


def _deer(d: dict, place: tuple, finish) -> None:
    """Stand the deer on its two foot halves, one bent to each side."""
    foot, tab, card = d["deer_foot"], d["deer_tab"], d["card_thickness"]
    if foot > d["bridge_deck"] or 2 * tab > d["bridge_width"]:
        raise ValueError("The feet of the deer must fit on the deck")
    if degrees(atan2(tab, d["deer_height"] * 0.55)) < 15:
        raise ValueError("The deer would tip over too easily")
    scale = d["deer_height"] / 4
    outline = [((x - 1.6) * scale, z * scale + card) for x, z in DEER]
    _sheet("Card deer", outline, (-card / 2, card / 2), finish).location = place
    for side in (-1, 1):
        x, y = place[0] + side * foot / 4, place[1] + side * tab / 2
        box("Deer foot", (x, y, place[2] + card / 2), (foot / 2, tab, card), finish, 0)


def assemble() -> None:
    """Check all sites against the same drawn trails and display the bridge waiting beside the map."""
    d = dimensions()
    width, depth, paper, road_width, bridge_width, bridge_length = (
        d[key]
        for key in ("sheet_width", "sheet_depth", "paper_thickness", "road_width", "bridge_width", "bridge_length")
    )
    sheet = material("Green paper", (0.36, 0.62, 0.17), (5, 5, 17), 0.006)
    plain = material("White paper", (0.95, 0.95, 0.93), (10, 10, 19), 0.004)
    yellow = material("Yellow pencil on paper", (0.92, 0.55, 0.07), (4, 4, 12), 0.007)
    ink = material("Forest pencil", (0.02, 0.12, 0.03), (3, 5, 10), 0.005)
    graphite = material("Pencil line", (0.05, 0.07, 0.10), (4, 4, 9), 0.004)
    base = box("Map sheet", (0, 0, paper / 2), (width, depth, paper), sheet, 0)
    road = box("Motorway", (0, 0, 1.5 * paper), (width, road_width, paper), plain, 0)
    brown = material("Brown pencil on card", (0.42, 0.20, 0.07), (4, 4, 12), 0.007)
    waiting = (19.5, -3.5, 0)
    high = _bridge(d, waiting, yellow)
    _deer(d, (waiting[0], waiting[1], high), brown)
    if not isclose(base.dimensions.x, road.dimensions.x, abs_tol=1e-5) or road.dimensions.y >= base.dimensions.y:
        raise ValueError("The paper motorway must span the whole map across its middle")
    overlap = (bridge_length - road.dimensions.y) / 2
    if not 0 < overlap < depth / 2 - road_width / 2:
        raise ValueError("The crossing must meet both sides of the road on the map")
    for x in range(-13, 15, 2):
        if min(abs(x - site) for site in (-d["site_offset"], 0, d["site_offset"])) < 1.45:
            continue
        _stroke("Road marking", ((x - 0.45, 0, 2 * paper), (x + 0.45, 0, 2 * paper)), graphite)
    trails = d["trail_reaches"]
    for front, back in trails:
        for x, side in ((front, -1), (back, 1)):
            if abs(x) > width / 2 - 1:
                raise ValueError("Trail needs room inside the side of the map")
            _stroke(
                "Animal trail",
                (
                    (x, side * road_width / 2, paper),
                    (x, side * 4.2, paper),
                    (x + 0.6, side * 6.1, paper),
                    (x + 0.3, side * 8.6, paper),
                ),
                ink,
            )
    for site, centre, expected in zip("ABC", (-d["site_offset"], 0, d["site_offset"]), (1, 3, 2)):
        left_edge = centre - bridge_width / 2
        right_edge = centre + bridge_width / 2
        if not -width / 2 <= left_edge < right_edge <= width / 2:
            raise ValueError(f"{site}: crossing extends beyond the paper")
        connected = [(a, b) for a, b in trails if left_edge <= min(a, b) and max(a, b) <= right_edge]
        if len(connected) != expected:
            raise ValueError(f"{site}: expected {expected} connected trails, found {len(connected)}")
        print(f"{site}: {len(connected)} connected trails, {overlap:g} cm overlap on each side")
        bpy.ops.object.text_add(location=(centre, 0, 2 * paper + 0.008))
        label = bpy.context.object
        label.name = f"Position {site}"
        label.data.body = site
        label.data.size = 2.4
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.materials.append(graphite)
    half = bridge_width / 2
    joined = sorted(
        (sum(start <= min(t) and max(t) <= start + half for t in trails) for start in (-half, 0, 7.7)), reverse=True
    )
    if joined[0] + joined[1] != 4:
        raise ValueError("Two flat bridges of half the width should be able to join four trails")
    print(f"Two {half:g} cm bridges: {joined[0] + joined[1]} connected trails")
    surface = material("Pale wooden table", (0.62, 0.47, 0.34), (2, 12, 14), 0.007)
    box("Table", (0, 0, -0.5), (140, 140, 1), surface, 0.05)
    light((-20, -14, 30), (0, 0, 0), 11000, 20)
    light((17, 18, 30), (0, 0, 0), 6500, 20)
