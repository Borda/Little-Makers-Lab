"""Check the ash map and lay the printed sheet on a table with three pencils and a ruler.

Purpose: Check that every eruption list on the printed map forms one clear trail and that the ruler read-off lands
    on the intended rim number, with one straight edge crossing all three villages. Also check that the sheet holds the map, the lists and the calibration square.
Scope: Work in centimetres from the prepared map. A village gets ash when its bearing from the volcano lies within
    the half band of the wind bearing. The check covers the drawn map, not real ash fall: height, grain size and
    changing wind are left out.
Usage: Run make model volcanic-ash or make render volcanic-ash from the project root.
Outputs: Print each eruption's villages, mean bearing and read-off, then leave the uncoloured sheet on the table.
Failure: Reject an ambiguous village near a band edge, a trail that points between numbers, villages too close,
    a map that leaves the sheet or a printed sheet that differs from dimensions.yaml.
Used by: The studio for the volcanic ash card and the chapter preview.
"""

from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path
from xml.etree import ElementTree

import bpy
from geometry import beveled_cylinder, flat_disc, mesh_object
from playroom import kitchen_table
from studio import box, dimensions, light, material

SVG = "{http://www.w3.org/2000/svg}"


def _offset(bearing, wind):
    """Return the smallest angle in degrees between a bearing and a rim number."""
    return abs((bearing - wind * 30 + 180) % 360 - 180)


def _position(d, bearing, distance):
    """Place a bearing and distance from the volcano in sheet centimetres, y measured down the page."""
    cx, cy = d["centre"]
    return cx + distance * sin(radians(bearing)), cy - distance * cos(radians(bearing))


def _check_villages(d):
    """Keep every village inside the rim and far enough from its neighbours to colour and label."""
    places = {name: _position(d, *spot) for name, spot in d["villages"].items()}
    for name, (_, distance) in d["villages"].items():
        if distance + d["village_radius"] > d["rim"] - d["map_margin"]:
            raise ValueError(f"Village {name} is too close to the rim")
        if distance < 3 * d["volcano"]:
            raise ValueError(f"Village {name} sits on the volcano")
    names = sorted(places)
    closest = min(
        hypot(places[a][0] - places[b][0], places[a][1] - places[b][1])
        for i, a in enumerate(names)
        for b in names[i + 1 :]
    )
    if closest < d["min_spacing"]:
        raise ValueError(f"Two villages are only {closest:.2f} cm apart")
    print(f"{len(names)} villages, closest pair {closest:.2f} cm apart")
    return places


def _check_trails(d):
    """Find each eruption's ash villages and check that the trail reads off to one rim number."""
    winds = list(d["eruptions"].values())
    for i, a in enumerate(winds):
        for b in winds[i + 1 :]:
            if _offset(a * 30, b) < d["min_bearing_gap"]:
                raise ValueError("Eruption winds are too similar")
    trails = {}
    for colour, wind in d["eruptions"].items():
        ash = []
        for name, (bearing, _) in d["villages"].items():
            off = _offset(bearing, wind)
            if d["half_band"] < off < d["clear_band"]:
                raise ValueError(f"Village {name} is ambiguous for the {colour} eruption")
            if off <= d["half_band"]:
                ash.append(name)
        if len(ash) < 3:
            raise ValueError(f"The {colour} trail needs at least three villages")
        x = sum(sin(radians(d["villages"][n][0])) for n in ash)
        y = sum(cos(radians(d["villages"][n][0])) for n in ash)
        mean = degrees(atan2(x, y)) % 360
        if _offset(mean, wind) > d["mean_tolerance"]:
            raise ValueError(f"The {colour} trail points between rim numbers")
        for name in ash:
            bearing, distance = d["villages"][name]
            if distance * sin(radians(_offset(bearing, wind))) >= d["village_radius"]:
                raise ValueError(f"The ruler edge towards {wind} misses village {name}")
        reach = max(d["villages"][n][1] for n in ash)
        print(f"{colour}: villages {' '.join(ash)}, mean bearing {mean:.1f} deg, read-off {wind}, reach {reach:g} cm")
        trails[colour] = ash
    return trails


def _check_sheet(d, places, trails):
    """Compare the printed map with the measurements and keep its parts on the sheet."""
    width, height = d["sheet"]
    cx, cy = d["centre"]
    outer = d["number_radius"] + 0.4
    if not (outer <= cx <= width - outer and outer <= cy and cy + outer <= d["list_top"]):
        raise ValueError("The rim numbers must fit above the eruption lists")
    x, y, side = d["calibration"]
    if x + side > width or y + side > height or y < d["list_top"]:
        raise ValueError("The calibration square must sit on the sheet beside the lists")
    if d["ruler"] < d["number_radius"]:
        raise ValueError("The ruler must reach from the volcano to the rim numbers")
    root = ElementTree.parse(Path(__file__).resolve().parents[1] / "drawings/craft.svg").getroot()
    drawn = {
        c.get("id").removeprefix("village-"): (float(c.get("cx")) / 10, float(c.get("cy")) / 10)
        for c in root.iter(f"{SVG}circle")
        if (c.get("id") or "").startswith("village-")
    }
    if drawn.keys() != places.keys():
        raise ValueError("The printed map and dimensions.yaml list different villages")
    for name, (px, py) in places.items():
        if hypot(px - drawn[name][0], py - drawn[name][1]) > 0.005:
            raise ValueError(f"Village {name} on the printed map differs from dimensions.yaml")
    lists = [t.text.split() for t in root.iter(f"{SVG}text") if t.text and t.text.split()[0] in places]
    lists = [row for row in lists if len(row) > 1]
    if lists != list(trails.values()):
        raise ValueError("The eruption lists on the sheet differ from the model trails")
    print(f"Sheet {width:g} x {height:g} cm, rim radius {d['rim']:g} cm, numbers at {d['number_radius']:g} cm")


def _page_point(d, x, y):
    """Turn sheet centimetres into table coordinates for the A4 page centred on the origin."""
    page_w, page_h = d["page"]
    ox, oy = d["sheet_offset"]
    return ox + x - page_w / 2, page_h / 2 - oy - y


def _scene(d, places):
    """Lay the uncoloured page, three pencils and a ruler on the kitchen table."""
    kitchen_table(*d["table"], material("Teal mat", (0.16, 0.36, 0.4), (12, 12, 12), 0.004))
    paper = material("Printer paper", (0.95, 0.95, 0.93), (30, 30, 30), 0.001)
    ink = material("Map ink", (0.03, 0.08, 0.13), (10, 10, 10), 0.001)
    land = material("Map land", (0.94, 0.89, 0.76), (20, 20, 20), 0.001)

    def label(value, x, y):
        curve = bpy.data.curves.new(f"Label {value}", "FONT")
        curve.body = str(value)
        curve.size = 1.4 * d["label"]
        curve.offset = 0.012
        curve.align_x = curve.align_y = "CENTER"
        curve.materials.append(ink)
        printed = bpy.data.objects.new(curve.name, curve)
        bpy.context.collection.objects.link(printed)
        printed.location = (x, y, 0.07)

    box("A4 page", (0, 0, 0.02), (d["page"][0], d["page"][1], 0.04), paper, 0.01)
    cx, cy = _page_point(d, *d["centre"])
    flat_disc("Map", (cx, cy, 0.045), d["rim"], 0.01, land)
    flat_disc("Map rim", (cx, cy, 0.043), d["rim"] + 0.05, 0.01, ink)
    for n in range(1, 13):
        a = radians(n * 30)
        r = d["rim"] - d["tick"] / 2
        tick = box("Rim tick", (cx + r * sin(a), cy + r * cos(a), 0.055), (0.05, d["tick"], 0.01), ink, 0)
        tick.rotation_euler.z = -a
        label(n, cx + d["number_radius"] * sin(a), cy + d["number_radius"] * cos(a))
    v = d["volcano"]
    rock = material("Volcano brown", (0.42, 0.22, 0.12), (10, 10, 10), 0.001)
    mesh_object(
        "Volcano", [(cx - v, cy - 0.6 * v, 0.06), (cx, cy + v, 0.06), (cx + v, cy - 0.6 * v, 0.06)], [(0, 1, 2)], rock
    )
    for name, (x, y) in places.items():
        px, py = _page_point(d, x, y)
        flat_disc(f"Village {name} rim", (px, py, 0.055), d["village_radius"], 0.01, ink, sides=32)
        flat_disc(f"Village {name}", (px, py, 0.06), d["village_radius"] - 0.05, 0.01, paper, sides=32)
        label(name, px + (-0.7 if name in d["left_letters"] else 0.7), py)
    length, radius = d["pencil"]
    bare = material("Bare pencil wood", (0.85, 0.62, 0.38), (25, 25, 8), 0.003)
    for i, colour in enumerate(((0.75, 0.12, 0.08), (0.1, 0.3, 0.7), (0.15, 0.5, 0.2))):
        lacquer = material("Pencil lacquer", colour, (12, 12, 12), 0.002, 0.4)
        x, y, z = 11.6 + 1.1 * i, 0.4 * i - 1, radius + 0.04
        pencil = beveled_cylinder("Pencil", (x, y, z), radius, length, lacquer, horizontal=True)
        pencil.rotation_euler.z = radians(90)
        for part, wide, narrow, start, tall, finish in (
            ("Pencil wood", radius, 0.12, 0, 1.0, bare),
            ("Pencil lead", 0.12, 0.02, 1.0, 0.35, lacquer),
        ):
            bpy.ops.mesh.primitive_cone_add(
                vertices=32,
                radius1=wide,
                radius2=narrow,
                depth=tall,
                location=(x, y + length / 2 + start + tall / 2, z),
                rotation=(-radians(90), 0, 0),
            )
            bpy.context.object.name = part
            bpy.context.object.data.materials.append(finish)
    wood = material("Ruler", (0.12, 0.42, 0.8), (15, 15, 15), 0.003, 0.4)
    ruler = box("Ruler", (-12.9, 0, 0.1), (3, d["ruler"], 0.2), wood, 0.05)
    ruler.rotation_euler.z = radians(-2)
    light((-40, -60, 90), (0, 0, 0), 50000, 90)
    light((50, 30, 80), (0, 0, 0), 22000, 80)


def assemble() -> None:
    """Check villages, trails and the printed sheet, then lay the uncoloured map on the table."""
    d = dimensions()
    places = _check_villages(d)
    trails = _check_trails(d)
    _check_sheet(d, places, trails)
    _scene(d, places)
    bpy.context.view_layer.update()
