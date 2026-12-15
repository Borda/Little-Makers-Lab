"""Build the card lift bridge and check its hinge, both stops, the swing and the boat clearance.

Purpose: Check the roll supports and skewer notches, the closed and open positions of the deck, the tail and
    counterweight swing, the string stop and the mast clearance in the boat lane.
Scope: Work in centimetres from the prepared geometry. The deck is a rigid flat card turning about the skewer
    centre. The straw hangs on the skewer by its bore. The open stop is the angle at which the clip bundle
    reaches the base board. Masses come from estimated densities and give the expected pull only; they do not
    include friction of the string over the straws.
Usage: Run make model lift-bridge or make render lift-bridge from the project root.
Outputs: Print measurements and leave the open bridge with one counterweight ball and the boat in the lane.
Failure: Reject a skewer that can leave its notches, a deck that rubs the rolls, a tail that hits the board or
    tower, an open deck that still blocks the mast or a counterweight that opens the deck on its own.
Used by: The studio for the lift bridge card and the chapter preview.
"""

from math import cos, degrees, hypot, pi, radians, sin

import bpy
from geometry import check_length, mesh_bounds, mesh_object, smooth_cylinder
from studio import box, dimensions, light, material


def _tube(name, d, centre, finish, notched):
    """Model a cardboard roll; a notched roll has two opposite V cuts on the skewer line."""
    r, h, wall = d["core_radius"], d["core_height"], d["core_wall"]
    depth, half = d["notch_depth"], d["notch_width"] / 2
    count = 96
    vertices = []
    for i in range(count):
        angle = 2 * pi * i / count
        top = h
        if notched:
            gap = min(abs(r * (angle - pi / 2)), abs(r * (angle - 3 * pi / 2)))
            top = h - depth * max(0.0, 1 - gap / half)
        for radius in (r, r - wall):
            for z in (0, top):
                vertices.append((centre[0] + radius * cos(angle), centre[1] + radius * sin(angle), centre[2] + z))
    faces = []
    for i in range(count):
        o0, o1, i0, i1 = (4 * i + k for k in range(4))
        p0, p1, q0, q1 = (4 * ((i + 1) % count) + k for k in range(4))
        faces += [(o0, p0, p1, o1), (i0, i1, q1, q0), (o1, p1, q1, i1), (o0, i0, q0, p0)]
    return mesh_object(name, vertices, faces, finish)


def _hinge(d):
    """Return the skewer centre height, the straw centre height and the deck underside above the skewer."""
    base = d["board"][2]
    skewer = base + d["core_height"] - d["notch_depth"] + d["skewer_radius"]
    straw = skewer + d["skewer_radius"] - d["straw_bore"]
    return skewer, straw, straw + d["straw_radius"] - skewer


def _turn(pivot, s, t, theta):
    """Place a deck point s along and t above the deck line after turning by theta about the skewer."""
    return s * cos(theta) - t * sin(theta), pivot + s * sin(theta) + t * cos(theta)


def _underside(pivot, under, theta, x):
    """Height of the deck underside line above the table at position x."""
    return pivot + under / cos(theta) + x * sin(theta) / cos(theta)


def _solve(f, lo, hi):
    """Find the root of an increasing function by bisection."""
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def _closed_angle(d, pivot, under):
    """Tilt the deck until its underside rests on the near rim of the far roll."""
    rim = d["board"][2] + d["core_height"]
    alpha = _solve(lambda a: _underside(pivot, under, a, d["far_gap"]) - rim, radians(-10), radians(10))
    if abs(degrees(alpha)) > 3:
        raise ValueError("The closed deck must lie nearly level on the far roll")
    if d["deck"][0] - d["tail"] - d["far_gap"] < 1.5:
        raise ValueError("The deck tip must rest at least 1.5 cm on the far roll")
    return alpha


def _string_points(d, pivot, under):
    """Return the attachment on the deck as a function of angle and the top of the front tower straw."""
    span, thick = d["deck"][0] - d["tail"], d["deck"][2]
    front = (-d["tower_gap"] - d["straw_radius"], d["board"][2] + d["tower"][2] + 2 * d["straw_radius"])

    def attach(theta):
        return _turn(pivot, span - d["string_inset"], under + thick, theta)

    return attach, front


def _open_angle(d, pivot, under, alpha):
    """Raise the deck until the clip bundle hanging behind the tower reaches the board."""
    attach, front = _string_points(d, pivot, under)
    length = hypot(attach(alpha)[0] - front[0], attach(alpha)[1] - front[1])
    drop = d["hook_height"] - d["bundle"]

    def travel(theta):
        point = attach(theta)
        return length - hypot(point[0] - front[0], point[1] - front[1]) - drop

    if travel(radians(80)) < 0:
        raise ValueError("The hook must reach the board before the deck stands upright")
    theta = _solve(travel, alpha, radians(80))
    point = attach(theta)
    gap = hypot(point[0] - front[0], point[1] - front[1])
    if gap < 3:
        raise ValueError("The open deck tip must stay clear of the tower straw")
    print(f"Open stop {degrees(theta):.1f} degrees after {drop:g} cm of string travel, tip {gap:.1f} cm from tower")
    return theta


def _check_hinge(d):
    """Check the skewer, notches, straw and side clearance between the rolls."""
    if not d["skewer_radius"] < d["straw_bore"] < d["straw_radius"]:
        raise ValueError("The skewer must turn freely inside the straw")
    if d["notch_depth"] < 2 * d["skewer_radius"] + 0.5:
        raise ValueError("The notch must hold the whole skewer below the rim")
    side = d["core_spacing"] / 2 - d["core_radius"] - d["deck"][1] / 2
    overhang = d["skewer_length"] / 2 - d["core_spacing"] / 2 - d["core_radius"]
    if side < 0.5 or overhang < 0.5:
        raise ValueError("Leave the deck room between the rolls and the skewer room to tape")
    if d["core_height"] / (2 * d["core_radius"]) > 2.5:
        raise ValueError("A roll this slender tips too easily")
    print(f"Deck {side:.2f} cm from each roll, skewer {overhang:.2f} cm past each roll")


def _check_swing(d, pivot, under, alpha, theta):
    """Keep the tail and both counterweight balls off the board and clear of the tower through the swing."""
    base, thick, r = d["board"][2], d["deck"][2], d["ball_diameter"] / 2
    low, back = 99.0, 99.0
    for step in range(101):
        angle = alpha + (theta - alpha) * step / 100
        for t in (under, under + thick):
            x, z = _turn(pivot, -d["tail"], t, angle)
            low, back = min(low, z - base), min(back, x + d["tower_gap"])
        x, z = _turn(pivot, -d["counterweight_at"], under + thick + r, angle)
        low, back = min(low, z - r - base), min(back, x - r + d["tower_gap"])
    if low < 1 or back < 1:
        raise ValueError("The tail and counterweight must swing clear of the board and the tower")
    print(f"Tail and balls at least {low:.1f} cm above the board and {back:.1f} cm from the tower")


def _check_boat(d, pivot, under, alpha, theta, deck_right):
    """The closed deck blocks the mast; the open deck leaves the lane free."""
    lane = d["boat_lane"] - d["cap"][0] / 2
    mast = d["board"][2] + d["cap"][1] + d["mast_length"] - d["mast_embed"]
    if not (d["river"][0] <= lane and lane + d["cap"][0] <= d["river"][1]):
        raise ValueError("The boat must sit inside the river")
    closed = _underside(pivot, under, alpha, lane)
    if mast < closed + 2:
        raise ValueError("The mast must be taller than the closed bridge")
    if deck_right < lane - 0.5:
        note = f"deck ends {lane - deck_right:.1f} cm before the hull"
    else:
        clear = _underside(pivot, under, theta, lane) - mast
        if clear < 1:
            raise ValueError("The open deck must clear the mast")
        note = f"underside {clear:.1f} cm above the mast"
    print(f"Mast top {mast:.1f} cm, closed underside {closed:.1f} cm at the hull; open: {note}")


def _moments(d, pivot, under, alpha, theta):
    """Estimate the pull and clip count for each counterweight; they must differ and need a pull."""
    length, width, _ = d["deck"]
    deck = d["card_density"] * length * width
    ball = d["clay_density"] * 4 / 3 * pi * (d["ball_diameter"] / 2) ** 3
    attach, front = _string_points(d, pivot, under)

    def arm(angle):
        x, z = attach(angle)
        dx, dz = front[0] - x, front[1] - pivot - (z - pivot)
        return abs(x * dz - (z - pivot) * dx) / hypot(dx, dz)

    previous = None
    for count in d["balls"]:
        moment = deck * (length / 2 - d["tail"]) - count * ball * d["counterweight_at"]
        start, end = moment * cos(alpha) / arm(alpha), moment * cos(theta) / arm(theta)
        if moment <= 0 or end >= start or (previous is not None and start >= previous):
            raise ValueError("Each ball must lower the pull without opening the deck on its own")
        previous = start
        print(
            f"Estimate, {count} balls: closing moment {moment:.0f} g cm, pull {start:.1f} g at rest "
            f"and {end:.1f} g at the stop, about {start / d['clip_mass']:.0f} clips before friction"
        )
    print(f"Estimated deck {deck:.1f} g, ball {ball:.1f} g, string arm {arm(alpha):.1f} cm when closed")


def _deck(d, pivot, under, theta, card):
    """Build the rigid card deck turned by theta and return it."""
    length, width, thick = d["deck"]
    corners = [(-d["tail"], under), (length - d["tail"], under), (length - d["tail"], under + thick)]
    corners.append((-d["tail"], under + thick))
    vertices = []
    for y in (-width / 2, width / 2):
        for s, t in corners:
            x, z = _turn(pivot, s, t, theta)
            vertices.append((x, y, z))
    faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    part = mesh_object("Card deck", vertices, faces, card)
    (_, x1), (y0, y1), _ = mesh_bounds(part)
    check_length("Deck width", round(y1 - y0, 4), width)
    return part, x1


def _axle(d, skewer, straw):
    """Lay the skewer across both notches and hang the straw on it under the deck."""
    wood = material("Bamboo skewer", (0.86, 0.7, 0.45), (30, 4, 4), 0.004)
    plastic = material("Striped straw", (0.95, 0.95, 0.97), (20, 20, 20), 0.003, 0.3)
    for name, z, radius, length, finish in (
        ("Skewer", skewer, d["skewer_radius"], d["skewer_length"], wood),
        ("Hinge straw", straw, d["straw_radius"], d["straw_length"], plastic),
    ):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=length, location=(0, 0, z))
        part = bpy.context.object
        part.name = name
        part.rotation_euler = (pi / 2, 0, 0)
        part.data.materials.append(finish)
    return plastic


def _tower(d, plastic, tape):
    """Stand the cereal box behind the rolls with a straw on each top edge."""
    depth, width, height = d["tower"]
    base, r = d["board"][2], d["straw_radius"]
    box_colour = material("Cereal box", (0.95, 0.5, 0.12), (8, 8, 8), 0.004)
    x = -d["tower_gap"] - depth / 2
    box("Cereal box", (x, 0, base + height / 2), (depth, width, height), box_colour, 0.15)
    box("Box stripe", (-d["tower_gap"] + 0.01, 0, base + height * 0.6), (0.05, width - 2, 5), tape, 0)
    tops = []
    for edge in (-d["tower_gap"] - r, -d["tower_gap"] - depth + r):
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=r, depth=7, location=(edge, 0, base + height + r))
        part = bpy.context.object
        part.name = "Edge straw"
        part.rotation_euler = (pi / 2, 0, 0)
        part.data.materials.append(plastic)
        tops.append((edge, base + height + 2 * r + d["cord_radius"]))
    return tops


def _string(d, start, tops):
    """Run the string from the deck tip over both tower straws down to the clip bundle on the board."""
    base, depth = d["board"][2], d["tower"][0]
    hang = -d["tower_gap"] - depth - d["cord_radius"]
    hook = base + d["bundle"]
    curve = bpy.data.curves.new("Cotton", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["cord_radius"]
    path = curve.splines.new("POLY")
    points = [start, tops[0], tops[1], (hang, base + d["tower"][2] + d["straw_radius"]), (hang, hook + 1)]
    path.points.add(len(points) - 1)
    for point, (x, z) in zip(path.points, points, strict=True):
        point.co = (x, 0, z, 1)
    curve.materials.append(material("White cotton", (0.88, 0.86, 0.8), (14, 14, 14), 0.01))
    bpy.context.collection.objects.link(bpy.data.objects.new("String", curve))
    metal = material("Paper clips", (0.72, 0.74, 0.78), (40, 40, 40), 0.001, 0.25)
    box("Hook", (hang, 0, hook + 0.5), (0.1, 0.8, 1), metal, 0)
    for k in range(7):
        box("Clip", (hang - 0.2 + 0.07 * k, -0.9 + 0.3 * k, base + d["bundle"] / 2), (0.08, 0.8, d["bundle"]), metal, 0)


def _boat(d):
    """Stand the pencil mast in plasticine in a bottle cap on the river lane."""
    base, (width, height) = d["board"][2], d["cap"]
    x = d["boat_lane"]
    smooth_cylinder(
        "Bottle cap",
        (x, 0, base + height / 2),
        width / 2,
        height,
        material("Blue cap", (0.08, 0.3, 0.8), (20, 20, 20), 0.002, 0.35),
        sides=48,
    )
    clay = material("Green plasticine", (0.2, 0.55, 0.2), (18, 18, 18), 0.006, 0.5)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(x, 0, base + height))
    lump = bpy.context.object
    lump.name = "Plasticine"
    lump.scale = (1.3, 1.3, 0.7)
    lump.data.materials.append(clay)
    length = d["mast_length"]
    smooth_cylinder(
        "Pencil mast",
        (x, 0, base + height - d["mast_embed"] + length / 2),
        d["mast_radius"],
        length,
        material("Yellow pencil", (1.0, 0.72, 0.08), (20, 20, 20), 0.002),
        sides=6,
    )


def _ball(d, pivot, under, theta, y, clay):
    """Press one counterweight ball onto the tail mark."""
    r = d["ball_diameter"] / 2
    x, z = _turn(pivot, -d["counterweight_at"], under + d["deck"][2] + r, theta)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=r, location=(x, y, z))
    ball = bpy.context.object
    ball.name = "Counterweight ball"
    ball.data.materials.append(clay)
    for face in ball.data.polygons:
        face.use_smooth = True


def _site(d):
    """Lay the kitchen table, base board and paper river, and stand the three rolls."""
    length, width, base = d["board"]
    centre = d["board_start"] + length / 2
    maple = material("Maple", (0.72, 0.48, 0.27), (0.2, 9, 6), 0.009)
    card = material("Corrugated card", (0.66, 0.47, 0.28), (3, 40, 3), 0.006)
    box("Kitchen table", (centre, 0, -1), (110, 70, 2), maple, 0.3)
    box("Base board", (centre, 0, base / 2), (length, width, base), card, 0.05)
    river = d["river"]
    paper = material("River paper", (0.3, 0.56, 0.86), (16, 16, 16), 0.002)
    box("River", ((river[0] + river[1]) / 2, 0, base + 0.01), (river[1] - river[0], width, 0.02), paper, 0)
    roll = material("Roll card", (0.8, 0.68, 0.5), (6, 6, 30), 0.004)
    for y in (-d["core_spacing"] / 2, d["core_spacing"] / 2):
        _tube("Notched roll", d, (0, y, base), roll, True)
    _tube("Far roll", d, (d["far_gap"] + d["core_radius"], 0, base), roll, False)
    if (
        d["board_start"] > -d["tower_gap"] - d["tower"][0] - 1
        or centre + length / 2 < d["far_gap"] + 2 * d["core_radius"]
    ):
        raise ValueError("The base board must carry the tower and the far roll")
    return card


def assemble() -> None:
    """Check the bridge from closed to open, then leave it open with one ball and the boat in the lane."""
    d = dimensions()
    _check_hinge(d)
    pivot, straw, under = _hinge(d)
    alpha = _closed_angle(d, pivot, under)
    theta = _open_angle(d, pivot, under, alpha)
    print(f"Skewer centre {pivot:.2f} cm above the table, closed deck {degrees(alpha):.2f} degrees")
    _check_swing(d, pivot, under, alpha, theta)
    _moments(d, pivot, under, alpha, theta)
    card = _site(d)
    _, right = _deck(d, pivot, under, theta, card)
    _check_boat(d, pivot, under, alpha, theta, right)
    plastic = _axle(d, pivot, straw)
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    tops = _tower(d, plastic, tape)
    attach, _ = _string_points(d, pivot, under)
    _string(d, attach(theta), tops)
    _boat(d)
    _ball(d, pivot, under, theta, 0, material("Red plasticine", (0.8, 0.12, 0.08), (18, 18, 18), 0.006, 0.5))
    light((-40, -120, 120), (5, 0, 12), 120000, 90)
    light((80, -40, 90), (5, 0, 10), 60000, 80)
