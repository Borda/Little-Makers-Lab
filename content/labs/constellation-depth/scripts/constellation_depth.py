"""Hang five paper stars under a card and check what an eye on the floor sees from three places.

Purpose: Check the card, the four tubes, the five star positions and heights, and the order of the stars seen from the centre, 20 cm left and 20 cm right.
Scope: Work in centimetres from the prepared geometry. Treat each star as a ball on a vertical thread, the eye as a point
    on the floor and the card as a flat roof. The checks cover sight lines, overlaps and the left-to-right order.
    They do not cover the sag of the card, the swing of the threads or how a child holds their head.
Usage: Run make model constellation-depth or make render constellation-depth from the project root.
Outputs: Print the apparent angle of each star and leave the whole setup in the shared Blender studio.
Failure: Reject a star outside the card, a ball touching the floor or a tube, a sight line blocked by a tube
    or the card, balls that overlap in a view, a gap below the minimum, or an order that differs from the card text.
Used by: The studio for the constellation depth card and the chapter preview.
"""

from itertools import pairwise
from math import atan, atan2, degrees, hypot

import bpy
from geometry import beveled_cylinder, mesh_bounds
from playroom import floorboards
from studio import box, dimensions, light, material

COLOURS = {
    "red": (0.8, 0.07, 0.05),
    "yellow": (0.98, 0.72, 0.05),
    "blue": (0.06, 0.28, 0.75),
    "green": (0.1, 0.55, 0.2),
    "orange": (0.95, 0.38, 0.03),
}


def _stars(d):
    """Return each star with its position: across, row from the front edge, and height of its centre."""
    stars = []
    for star in d["stars"]:
        hang = d["hang_near"] if star["row"] == d["rows"][0] else d["hang_far"]
        stars.append(
            {
                "name": star["name"],
                "x": star["x"],
                "y": star["row"],
                "z": d["tube_height"] - hang - d["star_radius"],
                "hang": hang,
            }
        )
    return stars


def _near_segment(point, start, end):
    """Return the distance in the floor plane from a point to a segment."""
    px, py = point
    (sx, sy), (ex, ey) = start, end
    length = (ex - sx) ** 2 + (ey - sy) ** 2
    t = max(0.0, min(1.0, ((px - sx) * (ex - sx) + (py - sy) * (ey - sy)) / length))
    return hypot(px - (sx + t * (ex - sx)), py - (sy + t * (ey - sy)))


def _check_layout(d, stars):
    """Check that each star hangs free inside the card and clear of the floor and the tubes."""
    r = d["star_radius"]
    for s in stars:
        if abs(s["x"]) > d["card_width"] / 2 - 2 or not 2 <= s["y"] <= d["card_depth"] - 2:
            raise ValueError(f"The {s['name']} star must hang inside the card")
        if s["z"] - r < 0.5:
            raise ValueError(f"The {s['name']} star touches the floor")
        for tx in (-d["tube_x"], d["tube_x"]):
            for ty in d["tube_y"]:
                if hypot(s["x"] - tx, s["y"] - ty) < r + d["tube_radius"] + 1:
                    raise ValueError(f"The {s['name']} star touches a tube")
    for i, a in enumerate(stars):
        for b in stars[i + 1 :]:
            if hypot(hypot(a["x"] - b["x"], a["y"] - b["y"]), a["z"] - b["z"]) < 2 * r + 0.5:
                raise ValueError(f"The {a['name']} and {b['name']} stars touch")


def _view(d, stars, label, eye_x):
    """Return each star's apparent angles from one eye position and check the sight lines."""
    eye = (eye_x, -d["eye_distance"], d["eye_height"])
    seen = {}
    for s in stars:
        run = hypot(s["x"] - eye[0], s["y"] - eye[1])
        star_top = s["z"] + d["star_radius"]
        under_edge = eye[2] + (star_top - eye[2]) * d["eye_distance"] / (d["eye_distance"] + s["y"])
        if max(star_top, under_edge) >= d["tube_height"]:
            raise ValueError(f"The card hides the {s['name']} star from {label}")
        for tx in (-d["tube_x"], d["tube_x"]):
            for ty in d["tube_y"]:
                gap = _near_segment((tx, ty), eye[:2], (s["x"], s["y"])) - d["tube_radius"]
                if gap < 0.5:
                    raise ValueError(f"A tube blocks the {s['name']} star from {label} by {-gap:.1f} cm")
        seen[s["name"]] = {
            "across": degrees(atan2(s["x"] - eye[0], s["y"] - eye[1])),
            "up": degrees(atan((s["z"] - eye[2]) / run)),
            "size": degrees(atan(d["star_radius"] / run)),
        }
    return seen


def _check_views(d, stars):
    """Check the order, the gaps and the overlaps seen from the centre, the left and the right."""
    shift = d["shift"]
    views = {"centre": 0, "left": -shift, "right": shift}
    for label, eye_x in views.items():
        seen = _view(d, stars, f"{label} {abs(eye_x):g} cm", eye_x)
        order = sorted(seen, key=lambda name: seen[name]["across"])
        if order != d["expected"][label]:
            raise ValueError(f"From the {label} the order is {order}, expected {d['expected'][label]}")
        gaps = [seen[b]["across"] - seen[a]["across"] for a, b in pairwise(order)]
        if min(gaps) < d["min_gap_deg"]:
            raise ValueError(f"From the {label} two stars are only {min(gaps):.2f} degrees apart")
        for i, a in enumerate(order):
            for b in order[i + 1 :]:
                apart = hypot(seen[a]["across"] - seen[b]["across"], seen[a]["up"] - seen[b]["up"])
                if apart < seen[a]["size"] + seen[b]["size"]:
                    raise ValueError(f"From the {label} the {a} and {b} stars overlap")
        text = ", ".join(f"{name} {seen[name]['across']:.1f}" for name in order)
        print(f"Eye {eye_x:+g} cm, apparent angle across (degrees): {text}; smallest gap {min(gaps):.2f}")
    return views


def _check_challenge(d):
    """Check the 10-12 challenge: the yellow star moved straight back to the last line keeps its place from the
    right."""
    back = d["rows"][-1]
    moved = [{**star, "row": back} if star["name"] == "yellow" else star for star in d["stars"]]
    stars = _stars({**d, "stars": moved})
    _check_layout(d, stars)
    seen = _view(d, stars, "the right with yellow at the back", d["shift"])
    order = sorted(seen, key=lambda name: seen[name]["across"])
    if order != d["expected"]["centre"]:
        raise ValueError(f"With yellow at the back the order from the right is {order}")
    print("Yellow moved to the last line, from the right: " + ", ".join(order))


def _frame(d, stars):
    """Build the card, the four tubes and the five stars on their threads."""
    kraft = material("Kraft card", (0.5, 0.32, 0.16), (0.4, 8, 6), 0.01)
    core = material("Roll core", (0.72, 0.58, 0.38), (0.3, 10, 8), 0.006)
    tape = material("Paper tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    ink = material("Pencil line", (0.08, 0.08, 0.1), (10, 10, 10), 0.001)
    thread = material("Cotton thread", (0.12, 0.2, 0.28), (14, 14, 14), 0.01)
    height, thick = d["tube_height"], d["card_thickness"]
    for tx in (-d["tube_x"], d["tube_x"]):
        for ty in d["tube_y"]:
            tube = beveled_cylinder("Roll core", (tx, ty, height / 2), d["tube_radius"], height, core)
            (x0, x1), _, (z0, z1) = mesh_bounds(tube)
            if abs((x1 - x0) / 2 - d["tube_radius"]) > 0.01 or abs((z1 - z0) - height) > 0.01:
                raise ValueError("A tube does not have the planned width and height")
    roof = box(
        "Card", (0, d["card_depth"] / 2, height + thick / 2), (d["card_width"], d["card_depth"], thick), kraft, 0.1
    )
    (cx0, cx1), (cy0, cy1), (cz0, _) = mesh_bounds(roof)
    if (
        abs(cz0 - height) > 0.01
        or abs((cx1 - cx0) - d["card_width"]) > 0.01
        or abs((cy1 - cy0) - d["card_depth"]) > 0.01
    ):
        raise ValueError("The card does not rest on the tubes at the planned height")
    for row in d["rows"]:
        box("Row line", (0, row, height - 0.01), (d["card_width"] - 2, 0.15, 0.02), ink, 0)
    for s in stars:
        r = d["star_radius"]
        rubber = material(f"Paper {s['name']}", COLOURS[s["name"]], (30, 30, 30), 0.012, 0.8)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(s["x"], s["y"], s["z"]))
        ball = bpy.context.object
        ball.name = f"Star {s['name']}"
        ball.data.materials.append(rubber)
        for face in ball.data.polygons:
            face.use_smooth = True
        length = height - (s["z"] + r)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=8, radius=d["thread_radius"], depth=length, location=(s["x"], s["y"], s["z"] + r + length / 2)
        )
        bpy.context.object.name = "Thread"
        bpy.context.object.data.materials.append(thread)
        behind = s["y"] + d["tape_square"] / 2
        box("Tape", (s["x"], behind, height - 0.03), (d["tape_square"], d["tape_square"], 0.06), tape, 0.01)


def _floor_marks(d, views):
    """Lay the paper tape across the floor with a mark for each place to rest the chin."""
    tape = material("Paper tape", (0.9, 0.58, 0.12), (12, 12, 12), 0.004)
    ink = material("Mark", (0.08, 0.08, 0.1), (10, 10, 10), 0.001)
    y = -d["eye_distance"]
    box("Floor tape", (0, y, 0.05), (d["tape_length"], d["tape_width"], 0.1), tape, 0.02)
    for x in views.values():
        box("Mark", (x, y, 0.11), (0.4, d["tape_width"], 0.02), ink, 0)


def assemble() -> None:
    """Check the three views, then build the card with its stars and the floor marks."""
    d = dimensions()
    stars = _stars(d)
    _check_layout(d, stars)
    views = _check_views(d, stars)
    _check_challenge(d)
    floorboards(0)
    _frame(d, stars)
    _floor_marks(d, views)
    print(
        f"Card {d['card_width']:g} by {d['card_depth']:g} cm at {d['tube_height']:g} cm, "
        f"tubes {2 * d['tube_x']:g} cm apart, eye {d['eye_distance']:g} cm from the front edge"
    )
    light((-70, -110, 150), (0, 6, 5), 160000, 120)
    light((90, -40, 130), (0, 6, 5), 90000, 100)
