"""Assemble a free-standing table fan with a crank.

Purpose: Check the pitch of all four blades, the two axle supports, the running clearances and the footing.
Scope: Dimensions are centimetres except the blade angle and the ballast mass. The fringe hangs still.
Usage: Run make model crank-propeller from the project root.
Outputs: Log the pitch and handedness of each blade, the hub joint, the clearances and the tipping force.
Failure: Raise an error if a blade leans the wrong way, a part collides or the axle parts do not fit.
Used by: The shared Blender studio for the opening illustration and chapter picture.
"""

from math import acos, cos, degrees, hypot, isclose, pi, radians, sin, tau

from geometry import mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

ARMS = 4


def _circle(radius: float, sides: int = 64) -> list[tuple[float, float]]:
    """Return a round outline around the origin."""
    return [(radius * cos(tau * i / sides), radius * sin(tau * i / sides)) for i in range(sides)]


def _corner(x: float, y: float, radius: float, start: float, sides: int = 8) -> list[tuple[float, float]]:
    """Return a quarter turn around x, y from the start angle in degrees."""
    return [
        (x + radius * cos(radians(start + 90 * i / sides)), y + radius * sin(radians(start + 90 * i / sides)))
        for i in range(sides + 1)
    ]


def _prism(name: str, outline: list, front: float, back: float, centre: tuple, surface):
    """Extrude an outline in the x and z axes from the front to the back."""
    count = len(outline)
    vertices = [(centre[0] + x, y, centre[1] + z) for y in (front, back) for x, z in outline]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, count + i, count + (i + 1) % count, (i + 1) % count) for i in range(count)]
    return mesh_object(name, vertices, faces, surface)


def _tube(name: str, inner: float, outer: float, front: float, back: float, centre: tuple, surface):
    """Roll an open tube along the axle."""
    sides = 48
    rings = ((inner, front), (inner, back), (outer, back), (outer, front))
    vertices = [(centre[0] + x, y, centre[1] + z) for r, y in rings for x, z in _circle(r, sides)]
    faces = [
        (a * sides + i, a * sides + (i + 1) % sides, (a + 1) % 4 * sides + (i + 1) % sides, (a + 1) % 4 * sides + i)
        for a in range(4)
        for i in range(sides)
    ]
    return mesh_object(name, vertices, faces, surface)


def _turned(points: list, arm: int) -> list[tuple[float, float]]:
    """Turn a pattern on the sheet by whole quarter turns, so no blade can come out mirrored."""
    for _ in range(arm):
        points = [(y, -x) for x, y in points]
    return points


def _rotor(d: dict, height: float, card, tint) -> list:
    """Cut one card rotor and lift its four flaps towards the front.

    The pattern uses the axes of the printed sheet, seen from the front with y pointing down.
    """
    reach, start, wide, rib = d["rotor_span"] / 2, d["fold_start"], d["flap_width"], d["rib_width"]
    pitch = radians(d["blade_pitch"])
    flat = []
    for arm in range(ARMS):
        # The inner corner of each rib runs straight to the fold of the next blade.
        tip = [(reach, 0), *reversed(_corner(reach - 1, -rib + 1, 1, -90)), (2, -rib), (0, -start)]
        flat += _turned(tip, arm)
    parts = [mesh_object("Flat card rotor", [(x, 0, height - y) for x, y in flat], [tuple(range(len(flat)))], card)]
    for arm in range(ARMS):
        outline = [(start, 0), (reach, 0), *_corner(reach - 2, wide - 2, 2, 0), (start, wide)]
        # A point at depth v below the fold rises towards the front.
        lifted = [(u, v * cos(pitch), -v * sin(pitch)) for u, v in outline]
        plane = _turned([(u, v) for u, v, _ in lifted], arm)
        vertices = [(x, depth[2], height - y) for (x, y), depth in zip(plane, lifted, strict=True)]
        parts.append(mesh_object("Raised card blade", vertices, [tuple(range(len(vertices)))], tint))
    for part in parts:
        part.modifiers.new("Card thickness", "SOLIDIFY").thickness = 0.035
    return parts


def _push(blade, height: float) -> tuple[float, float]:
    """Return the pitch of a blade and which way it pushes air when the crank turns right.

    The crank side looks towards the front, along minus y. Turning right there moves the blade on
    plus x upwards. A negative push drives the air forwards to the fringe.
    """
    points = [blade.matrix_world @ v.co for v in blade.data.vertices]
    middle = sum(points, Vector()) / len(points)
    normal = (points[1] - points[0]).cross(points[-1] - points[0]).normalized()
    pitch = degrees(acos(min(1, abs(normal.y))))
    travel = Vector((-(middle.z - height), 0, middle.x)).normalized()
    if normal.dot(travel) < 0:
        normal = -normal
    return pitch, normal.y


def _fringe(d: dict, mats: dict) -> tuple[float, float]:
    """Hang the tissue on a pencil on the second box and return its lowest point and its nearest strip."""
    y, radius, half = -d["fringe_gap"], 0.35, d["fringe_width"] / 2
    left = d["rotor_span"] / 2 + d["fringe_box_gap"]
    box(
        "Fringe box",
        (left + d["box_width"] / 2, y, d["box_height"] / 2),
        (d["box_width"], d["box_depth"], d["box_height"]),
        mats["kraft"],
        0.14,
    )
    level = d["box_height"] + radius
    pencil = _prism("Pencil for fringe", _circle(radius, 6), 0, d["pencil_length"], (0, 0), mats["pencil"])
    # The pencil lies across the view, so turn its long axis from y to x.
    pencil.matrix_world = Matrix.Translation((-half, y, level)) @ Matrix.Rotation(radians(-90), 4, "Z")
    for x in (left + 1.2, left + 3):
        box("Tape holding pencil", (x, y, level + radius + 0.01), (1.2, 0.7, 0.04), mats["tape"], 0.01)
        for sign in (-1, 1):
            side = box("Tape holding pencil", (x, y + sign * 0.8, level), (1.2, 1.1, 0.04), mats["tape"], 0.01)
            side.rotation_euler.x = -sign * radians(40)
    top, header, front = level + radius, 1.5, y - radius - 0.03
    box("Uncut tissue header", (0, front, top - header / 2), (2 * half, 0.03, header), mats["tissue"], 0.01)
    box("Tape on the fringe", (0, front - 0.03, top - 0.35), (2 * half - 0.4, 0.03, 0.6), mats["tape"], 0.01)
    strand, tips = 2 * half / 5, []
    for index in range(5):
        x = -half + index * strand
        tip = (x + 0.05, front + 0.1 * (-1) ** index, top - d["fringe_length"])
        tips.append(tip)
        strip = mesh_object(
            "Tissue fringe",
            [
                (x + 0.03, front, top - header),
                (x + strand - 0.03, front, top - header),
                (tip[0] + strand - 0.1, *tip[1:]),
                tip,
            ],
            [(0, 1, 2, 3)],
            mats["tissue"],
        )
        strip.modifiers.new("Tissue thickness", "SOLIDIFY").thickness = 0.012
    return min(tip[2] for tip in tips), max(y + radius, *(tip[1] for tip in tips))


def _tower(d: dict, mats: dict) -> None:
    """Stand the weighted box on the table with its lid taped shut."""
    middle = d["box_gap"] + d["box_depth"] / 2
    size = (d["box_width"], d["box_depth"], d["box_height"])
    box("Tower box", (0, middle, d["box_height"] / 2), size, mats["kraft"], 0.14)
    for y in (d["box_gap"] - 0.01, d["box_gap"] + d["box_depth"] + 0.01):
        rim = _circle(d["hole"] / 2, 32)
        _prism("Round hole in the wall", rim, y - 0.005, y + 0.005, (0, _axle_height(d)), mats["hole"])
    lid = (d["box_width"] - 0.6, 1.6, 0.03)
    box("Tape closing the box", (0, middle, d["box_height"] + 0.01), lid, mats["tape"], 0.01)


def _axle_height(d: dict) -> float:
    """Return the height of the crosses on both walls."""
    return d["box_height"] - d["axle_drop"]


def _pin(origin: tuple, along: tuple, squeeze: tuple, width: tuple, opening: float, mats: dict) -> list:
    """Build a spring clothespin whose jaws close around the origin.

    The legs run along the first axis, the jaws close along the second and the third holds both faces.
    """
    notch = [(-0.4 * cos(pi * i / 12), 0.4 * sin(pi * i / 12)) for i in range(13)]
    half = [(-1, 0), *notch, (0.9, 0), (6.2, 0.55), (6.2, 1.05), (1.6, 0.8), (-1, 0.45)]
    if opening:
        half = [point for point in half if point not in notch]
    count, base = len(half), Vector(origin)
    axes = [Vector(axis) for axis in (along, squeeze)]
    parts = []
    for sign in (-1, 1):
        vertices = []
        for level in width:
            for s, t in half:
                spread = t + 0.01 + opening * (1 - max(s, 0) / 6.2)
                vertices.append(base + axes[0] * s + axes[1] * sign * spread + Vector(level))
        faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
        faces += [(i, count + i, count + (i + 1) % count, (i + 1) % count) for i in range(count)]
        parts.append(mesh_object("Wooden clothespin half", vertices, faces, mats["wood"]))
    return parts


def _axle(d: dict, mats: dict) -> tuple[list, dict]:
    """Put the hub, the rubber bands and the two clothespins on the pencil."""
    height = _axle_height(d)
    centre = (0, height)
    corner, nose = d["axle_corners"] / 2, -d["axle_nose"]
    band, wide = d["band_diameter"] / 2, d["band_width"]
    behind = 0.06
    stop = d["band_distance"]
    crank = d["box_gap"] + d["box_depth"] + d["crank_gap"]
    parts = [
        _prism("Yellow card hub", _circle(d["hub_disc"] / 2), 0.02, 0.055, centre, mats["gold"]),
        _prism("Hexagonal orange pencil", _circle(corner, 6), nose, nose + d["axle_length"], centre, mats["axle"]),
    ]
    for start in (-0.03 - wide, behind, stop):
        for turn in range(3):
            step = wide / 3
            edge = start + turn * step
            parts.append(
                _tube("Green rubber band", corner - 0.05, band, edge, edge + step - 0.02, centre, mats["band"])
            )
    arm = d["crank_arm"]
    faces = ((0, 0, 0), (0, d["pin_width"], 0))
    crank_pin = _pin((0, crank, height), (0, 0, 1), (1, 0, 0), faces, 0, mats)
    # The second clothespin bites one leg of the first and points back to the child.
    inner = 0.55 * (arm - 0.9) / 5.3
    outer = 0.8 + 0.25 * (arm - 1.6) / 4.6
    side = (inner + outer) / 2 + 0.01
    half = d["pin_width"] / 2
    origin = (side, crank + half, height + arm)
    handle = _pin(origin, (0, 1, 0), (1, 0, 0), ((0, 0, -half), (0, 0, half)), (outer - inner) / 2, mats)
    fit = {
        "crank": crank,
        "front": d["box_gap"] - stop - wide,
        "free leg": side - (outer - inner) / 2 - 0.62 + inner,
        "knuckles": arm - half - corner,
        "stub": nose + d["axle_length"] - crank - d["pin_width"],
    }
    return parts + crank_pin + handle, fit


def assemble() -> None:
    """Check four matching blades on an axle that runs through both walls of the tower."""
    d = dimensions()
    height = _axle_height(d)
    mats = {
        "card": material("Pale teal card", (0.38, 0.76, 0.70), (13, 16, 14), 0.011),
        "tint": material("Teal folded card", (0.055, 0.51, 0.51), (15, 15, 15), 0.012),
        "kraft": material("Box board", (0.64, 0.39, 0.16), (12, 14, 14), 0.017),
        "gold": material("Yellow card", (0.90, 0.55, 0.06), (13, 13, 13), 0.01),
        "hole": material("Dark hole in cardboard", (0.05, 0.03, 0.02), (13, 13, 13), 0),
        "band": material("Green rubber band", (0.10, 0.36, 0.10), (13, 13, 13), 0),
        "tape": material("Paper tape", (0.82, 0.64, 0.23), (13, 13, 13), 0.008),
        "axle": material("Orange pencil", (0.90, 0.23, 0.045), (11, 12, 12), 0.004),
        "wood": material("Pale wooden clothespin", (0.72, 0.50, 0.26), (5, 5, 16), 0.006),
        "pencil": material("Blue pencil", (0.057, 0.22, 0.60), (7, 18, 18), 0.007),
        "tissue": material("Ivory tissue", (0.94, 0.91, 0.82), (20, 18, 21), 0.015),
    }
    rotor = _rotor(d, height, mats["card"], mats["tint"])
    _tower(d, mats)
    axle, fit = _axle(d, mats)
    tip_low, nearest = _fringe(d, mats)

    readings = [_push(blade, height) for blade in rotor[1:]]
    for number, (pitch, push) in enumerate(readings, 1):
        way = "towards" if push < 0 else "away from"
        print(f"Blade {number}: pitch {pitch:.1f}°, crank right pushes air {way} the fringe")
    if not all(isclose(pitch, d["blade_pitch"], abs_tol=0.01) and push < 0 for pitch, push in readings):
        raise ValueError("All four blades must lean the same way.")

    corners = [v.co for part in rotor for v in part.data.vertices]
    sweep = max(hypot(v.x, v.z - height) for v in corners)
    table_gap = height - sweep
    blade_gap = min(v.y for v in corners) - nearest
    side_gap = d["rotor_span"] / 2 + d["fringe_box_gap"] - sweep
    root = d["hub_disc"] / 2 - d["fold_start"]
    # The six tabs of the star fold at the flat sides of the pencil. The slits reach past its corners.
    tab = d["axle_corners"] / 2 * cos(pi / 6)
    slit = d["star"] / 2 - d["axle_corners"] / 2
    play = d["hole"] - d["axle_corners"]
    stop = d["band_diameter"] - d["hole"]
    crank_low = height - d["crank_arm"] - d["pin_width"] / 2
    in_stream = d["fold_start"] < height - tip_low < sweep
    # Sideways force on the raised handle that would lift one edge of the box, without a hand on the tower.
    tipping = d["ballast"] * 9.81 * (d["box_width"] / 2) / (height + d["crank_arm"])
    clear = (table_gap, blade_gap, side_gap, slit, play, stop, crank_low, *fit.values())
    if min(clear) <= 0 or root < 0.5 or d["band_width"] < tab or not in_stream or tipping < 1:
        raise ValueError("Check the running clearances, the hub joint, the fringe and the weight.")
    print(
        f"Sweep radius {sweep:.3f} cm; above the table {table_gap:.2f} cm; to the tower {d['box_gap'] - 0.055:.2f} cm"
    )
    print(f"Hub disc covers {root:.2f} cm of each folded blade root")
    print(
        f"Hub joint: six tabs of {tab:.2f} cm under a band {d['band_width']:.2f} cm wide; slits pass the corners by {slit:.2f} cm"
    )
    print(
        f"Pencil play {play:.2f} cm in both walls {d['box_depth']} cm apart; band wider than the hole by {stop:.2f} cm"
    )
    print(f"Running gaps: band to front wall {fit['front']:.2f} cm, clothespin to back wall {d['crank_gap']:.2f} cm")
    print(
        f"Handle: {fit['knuckles']:.2f} cm from the pencil, {fit['free leg']:.2f} cm from the free leg; pencil stub {fit['stub']:.2f} cm"
    )
    print(f"Fringe: {blade_gap:.2f} cm from the blades, tips {height - tip_low:.2f} cm below the axle")
    print(f"Fringe box: {side_gap:.2f} cm from the sweep; sideways push to tip the fan {tipping:.1f} N")

    # Show the same checked rotor partway through a turn, with the crank turned by the same angle.
    pivot = Vector((0, 0, height))
    pose = Matrix.Translation(pivot) @ Matrix.Rotation(radians(-28), 4, "Y") @ Matrix.Translation(-pivot)
    for part in (*rotor, *axle):
        part.matrix_world = pose @ part.matrix_world

    backdrop = material("Lilac-grey work surface", (0.44, 0.43, 0.58), (4, 4, 4), 0.006)
    box("Worktop", (0, 0, -1), (105, 115, 2), backdrop, 0.12)
    light((-29, -29, 34), (0, 0, 9), 14200, 25)
    light((26, 19, 34), (0, 0, 8), 10200, 23)
