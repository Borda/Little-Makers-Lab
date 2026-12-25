"""Hang five paper stars in a parcel box and check what an eye on the floor sees from three places.

Purpose: Check the box, its flaps, the five star positions and heights, and the order of the stars seen from the centre, 20 cm left and 20 cm right.
Scope: Work in centimetres from the prepared geometry. Treat each star as a ball on a vertical thread, the eye as a point
    on the floor and the walls, roof and flaps as flat sheets. The checks cover sight lines, overlaps and the
    left-to-right order, also for the smallest and largest box that the supplies allow.
    They do not cover the swing of the threads, the hold of the tape or how a child holds their head.
Usage: Run make model constellation-depth or make render constellation-depth from the project root.
Outputs: Print the apparent angle of each star and leave the whole setup in the shared Blender studio.
Failure: Reject a star outside the box or touching a wall, a sight line that meets a wall, the roof, a flap or the
    thread of another star, stars that overlap in a view, a gap below the minimum, a thread that is too short, or an
    order that differs from the card text.
Used by: The studio for the constellation depth card and the chapter preview.
"""

from itertools import pairwise
from math import atan, atan2, cos, degrees, hypot, pi, radians, sin

import bpy
from geometry import mesh_bounds, mesh_object, plan_stroke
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
    return [
        {
            "name": star["name"],
            "x": star["x"],
            "y": star["row"],
            "z": star.get("under", d["star_low"] if star["row"] == d["rows"][0] else d["star_high"]) + d["star_radius"],
        }
        for star in d["stars"]
    ]


def _near_segment(point, start, end):
    """Return the distance in the floor plane from a point to a segment."""
    px, py = point
    (sx, sy), (ex, ey) = start, end
    length = (ex - sx) ** 2 + (ey - sy) ** 2
    t = max(0.0, min(1.0, ((px - sx) * (ex - sx) + (py - sy) * (ey - sy)) / length))
    return hypot(px - (sx + t * (ex - sx)), py - (sy + t * (ey - sy)))


def _walls(d):
    """Return both side walls and both opened side flaps as lines in the floor plane."""
    inner = d["box_width"] / 2 - d["box_wall"]
    turn = radians(d["flap_turn"])
    lines = []
    for side in (-1, 1):
        lines.append(((side * inner, 0), (side * inner, d["box_depth"])))
        tip = (side * (inner + d["flap"] * sin(turn)), -d["flap"] * cos(turn))
        lines.append(((side * inner, 0), tip))
    return lines


def _check_layout(d, stars):
    """Check that each star hangs free inside the box and that one thread length suits every star."""
    r, wall = d["star_radius"], d["box_wall"]
    longest = 0
    for s in stars:
        if abs(s["x"]) > d["box_width"] / 2 - wall - r - 1 or not r + 1 <= s["y"] <= d["box_depth"] - wall - r - 0.3:
            raise ValueError(f"The {s['name']} star must hang clear of the walls")
        if s["z"] + r > d["box_height"] - wall - 2:
            raise ValueError(f"The {s['name']} star hangs too close to the roof")
        longest = max(longest, d["box_height"] - s["z"] - r + d["thread_in_ball"] + d["tape_square"])
    if longest > d["thread_length"]:
        raise ValueError(f"A thread needs {longest:.1f} cm")
    for i, a in enumerate(stars):
        for b in stars[i + 1 :]:
            if hypot(a["x"] - b["x"], a["y"] - b["y"]) < 2 * r + 0.5:
                raise ValueError(f"The {a['name']} and {b['name']} stars touch")
    return longest


def _view(d, stars, label, eye_x):
    """Return each star's apparent angles from one eye position and check the sight lines."""
    eye = (eye_x, -d["eye_distance"], d["eye_height"])
    r = d["star_radius"]
    seen = {}
    for s in stars:
        run = hypot(s["x"] - eye[0], s["y"] - eye[1])
        # The hanging top flap would reach down to half the height, so the view must pass below the roof edge.
        at_edge = eye[2] + (s["z"] + r - eye[2]) * d["eye_distance"] / (d["eye_distance"] + s["y"])
        if max(s["z"] + r, at_edge) > d["box_height"] - d["box_wall"] - 0.5:
            raise ValueError(f"The roof hides the {s['name']} star from {label}")
        for start, end in _walls(d):
            steps = [i / 100 for i in range(101)]
            sight = [(eye[0] + t * (s["x"] - eye[0]), eye[1] + t * (s["y"] - eye[1])) for t in steps]
            gap = min(_near_segment(point, start, end) for point in sight) - r
            if gap < 0.5:
                raise ValueError(f"A wall or flap comes {gap:.2f} cm from the view of the {s['name']} star, {label}")
        seen[s["name"]] = {
            "across": degrees(atan2(s["x"] - eye[0], s["y"] - eye[1])),
            "up": degrees(atan((s["z"] - eye[2]) / run)),
            "size": degrees(atan(r / run)),
        }
    return seen


def _order(d, stars, label, eye_x, expected):
    """Check the order, the gaps and the overlaps from one place and return the angles in that order."""
    seen = _view(d, stars, label, eye_x)
    order = sorted(seen, key=lambda name: seen[name]["across"])
    if order != expected:
        raise ValueError(f"From {label} the order is {order}, expected {expected}")
    for i, a in enumerate(order):
        for b in order[i + 1 :]:
            apart = hypot(seen[a]["across"] - seen[b]["across"], seen[a]["up"] - seen[b]["up"])
            if apart < seen[a]["size"] + seen[b]["size"]:
                raise ValueError(f"From {label} the {a} and {b} stars overlap")
    return [(name, seen[name]["across"]) for name in order]


def _check_views(d, stars, report=True):
    """Check what the child sees from the centre, the left and the right."""
    views = {"centre": 0, "left": -d["shift"], "right": d["shift"]}
    for label, eye_x in views.items():
        row = _order(d, stars, f"{label} {abs(eye_x):g} cm", eye_x, d["expected"][label])
        gap = min(b[1] - a[1] for a, b in pairwise(row))
        if gap < d["min_gap_deg"]:
            raise ValueError(f"From the {label} two stars are only {gap:.2f} degrees apart")
        if report:
            text = ", ".join(f"{name} {angle:.1f}" for name, angle in row)
            print(f"Eye {eye_x:+g} cm, apparent angle across (degrees): {text}; smallest gap {gap:.2f}")
    return views


def _check_challenge(d, report=True):
    """Check the 10-12 challenge: yellow moved to the spare hole at the same height keeps its place from the right."""
    back = d["rows"][-1]
    moved = [{**s, "row": back, "under": d["star_low"]} if s["name"] == "yellow" else s for s in d["stars"]]
    stars = _stars({**d, "stars": moved})
    _check_layout(d, stars)
    row = _order(d, stars, "the right with yellow at the back", d["shift"], d["expected"]["centre"])
    if report:
        print("Yellow moved to the last line, from the right: " + ", ".join(name for name, _ in row))


def _check_boxes(d):
    """Repeat every check for the smallest and largest box that the supplies allow."""
    lengths = []
    for width in d["box_widths"]:
        for depth in d["box_depths"]:
            for height in d["box_heights"]:
                other = {**d, "box_width": width, "box_depth": depth, "box_height": height, "flap": height / 2}
                stars = _stars(other)
                lengths.append(_check_layout(other, stars))
                _check_views(other, stars, report=False)
                _check_challenge(other, report=False)
    print(
        "The same orders hold for boxes "
        + ", ".join(f"{low:g} to {high:g} cm" for low, high in (d["box_widths"], d["box_depths"], d["box_heights"]))
        + f" wide, deep and high; the longest thread needs {max(lengths):.1f} of {d['thread_length']:g} cm"
    )


def _flap(name, hinge, tip, low, high, thick, surface):
    """Stand one flap on its fold as a thin upright sheet."""
    (x0, y0), (x1, y1) = hinge, tip
    length = hypot(x1 - x0, y1 - y0)
    part = box(name, (0, 0, 0), (length, thick, high - low), surface, 0.05)
    part.location = ((x0 + x1) / 2, (y0 + y1) / 2, (low + high) / 2)
    part.rotation_euler.z = atan2(y1 - y0, x1 - x0)
    return part


def _theatre(d, stars):
    """Build the box with its four flaps, the drawn star and the five paper stars on their threads."""
    kraft = material("Kraft card", (0.56, 0.37, 0.2), (0.4, 8, 6), 0.006)
    tape = material("Paper tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    ink = material("Pencil line", (0.08, 0.08, 0.1), (10, 10, 10), 0.001)
    w, depth, h, t, flap = (d[key] for key in ("box_width", "box_depth", "box_height", "box_wall", "flap"))
    floor = box("Box floor", (0, depth / 2, t / 2), (w, depth, t), kraft, 0.05)
    roof = box("Box roof", (0, depth / 2, h - t / 2), (w, depth, t), kraft, 0.05)
    box("Box back", (0, depth - t / 2, h / 2), (w, t, h - 2 * t), kraft, 0.05)
    for side in (-1, 1):
        box("Box side", (side * (w - t) / 2, depth / 2, h / 2), (t, depth, h - 2 * t), kraft, 0.05)
        turn = radians(d["flap_turn"])
        hinge = (side * (w - t) / 2, 0)
        tip = (hinge[0] + side * flap * sin(turn), -flap * cos(turn))
        _flap("Side flap", hinge, tip, 0.05, h, t, kraft)
    box("Bottom flap", (0, -flap / 2, t / 2), (w - 1, flap, t), kraft, 0.05)
    sign = box("Raised top flap", (0, t / 2, h + flap / 2), (w, t, flap), kraft, 0.05)
    _, _, (_, high) = mesh_bounds(roof)
    if abs(high - h) > 0.01 or abs(mesh_bounds(floor)[2][0]) > 0.01 or abs(mesh_bounds(sign)[2][0] - h) > 0.01:
        raise ValueError("The box does not have the planned height, or the raised flap leaves the roof")
    points = []
    for i in range(10):
        radius, angle = (5 if i % 2 == 0 else 2.1), pi / 2 + i * pi / 5
        points.append((radius * cos(angle), -0.03, h + flap / 2 + radius * sin(angle) - 0.4))
    drawn = material("Yellow crayon", (0.98, 0.66, 0.04), (20, 20, 20), 0.004)
    mesh_object(
        "Drawn star",
        [(0, -0.03, h + flap / 2 - 0.4), *points],
        [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)],
        drawn,
    )
    for side in (-1, 1):
        # A strip runs from the back of the raised flap to the roof and stops it falling forwards.
        y0, z0, y1, z1 = t + 0.05, h + 6, 6, h + 0.05
        strip = box("Tape", (0, 0, 0), (d["tape_square"], hypot(y1 - y0, z1 - z0), 0.05), tape, 0)
        strip.location = (side * 15, (y0 + y1) / 2, (z0 + z1) / 2)
        strip.rotation_euler.x = atan2(z1 - z0, y1 - y0)
    for row in d["rows"]:
        box("Row line", (0, row, h + 0.01), (w - 2, 0.12, 0.02), ink, 0)
    thread = material("Cotton thread", (0.12, 0.2, 0.28), (14, 14, 14), 0.01)
    for s in stars:
        r = d["star_radius"]
        paper = material(f"Paper {s['name']}", COLOURS[s["name"]], (30, 30, 30), 0.012, 0.8)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=(s["x"], s["y"], s["z"]))
        ball = bpy.context.object
        ball.name = f"Star {s['name']}"
        ball.data.materials.append(paper)
        for face in ball.data.polygons:
            face.use_smooth = True
        length = h - (s["z"] + r)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=8, radius=d["thread_radius"], depth=length, location=(s["x"], s["y"], s["z"] + r + length / 2)
        )
        bpy.context.object.name = "Thread"
        bpy.context.object.data.materials.append(thread)
        box("Tape", (s["x"], s["y"] + 0.6, h + 0.05), (d["tape_square"], d["tape_square"], 0.06), tape, 0.01)


def _floor_marks(d, views):
    """Lay the paper tape across the floor with a mark for each place to rest the chin."""
    tape = material("Paper tape", (0.9, 0.58, 0.12), (12, 12, 12), 0.004)
    ink = material("Mark", (0.08, 0.08, 0.1), (10, 10, 10), 0.001)
    y = -d["eye_distance"]
    box("Floor tape", (0, y, 0.05), (d["tape_length"], d["tape_width"], 0.1), tape, 0.02)
    for x in views.values():
        plan_stroke("Mark", (x, y - d["tape_width"] / 2), (x, y + d["tape_width"] / 2), 0.115, ink, 0.4)


def assemble() -> None:
    """Check the three views, then build the star theatre and the floor marks."""
    d = dimensions()
    stars = _stars(d)
    _check_layout(d, stars)
    views = _check_views(d, stars)
    _check_challenge(d)
    _check_boxes(d)
    floorboards(0)
    _theatre(d, stars)
    _floor_marks(d, views)
    print(
        f"Box {d['box_width']:g} by {d['box_depth']:g} by {d['box_height']:g} cm, stars {d['star_low']:g} and "
        f"{d['star_high']:g} cm above its floor, eye {d['eye_distance']:g} cm from the opening"
    )
    light((-70, -110, 150), (0, 6, 12), 160000, 120)
    light((60, -150, 60), (0, 8, 12), 150000, 100)
