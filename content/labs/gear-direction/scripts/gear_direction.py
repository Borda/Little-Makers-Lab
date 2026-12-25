"""Build the three cardboard gears and verify the nominal tooth mesh.

Purpose: Model the assembled workshop parts from the same cut profile used in the tracing sheet.
Scope: Dimensions are centimetres. The gears lie flat against the bottom of a shoebox that stands on its long
    side. A split pin holds each gear and spreads its legs inside the box. The model checks clearances and
    discrete positions of one repeating tooth pair, also with the play of the pins in their holes. It does not
    model deformed teeth, hole wear, cardboard stiffness, friction or hand-cut tolerances. The optional bottle-cap gears
    are checked in plan as round toothpick teeth on matching caps, across the stated cap sizes and
    placement tolerances. They are hidden from the render. Glue, tape, tooth bending and tip wedging
    are not modelled.
Usage: Run make model gear-direction or make lab gear-direction from the repository root.
Outputs: Populate the Blender opening scene with the complete three-gear arrangement and report measured fit.
Failure: Invalid dimensions, interference or a loose mesh stop model generation.
Used by: The shared Blender studio and the local drawing generator, which imports the planar profile.
"""

from itertools import pairwise, product
from math import acos, cos, degrees, hypot, inf, isclose, pi, radians, sin, sqrt, tan


def tooth_outline(d: dict, phase: float = 0.0) -> list[tuple[float, float]]:
    """Trace matching involute flanks and blunt tooth tips from the measured pitch circle."""
    teeth = d["teeth"]
    sweep = 2 * pi / teeth
    pitch = d["pitch_radius"]
    pressure = radians(d["pressure_degrees"])
    base = pitch * cos(pressure)
    half_pitch_angle = d["pitch_tooth_width"] / (2 * pitch)
    root, tip = d["root_radius"], d["tip_radius"]
    radii = [base + (tip - base) * step / 8 for step in range(9)]
    angles = []
    for radius in radii:
        pressure_at_radius = acos(base / radius)
        angles.append(half_pitch_angle + tan(pressure) - pressure - (tan(pressure_at_radius) - pressure_at_radius))
    if not root < base < pitch < tip or not 0 < angles[-1] < angles[0] < sweep / 2:
        raise ValueError("Tooth must have positive tip width and a root gap")

    # The low radial segments are clear of the active flanks in the nominal assembly.
    one_tooth = [(root, -sweep / 2), (root, -angles[0])]
    one_tooth.extend(zip(radii, (-a for a in angles)))
    one_tooth.append((tip, 0))
    one_tooth.extend(zip(reversed(radii), reversed(angles)))
    one_tooth.append((root, angles[0]))
    return [
        (r * cos(phase + tooth * sweep + a), r * sin(phase + tooth * sweep + a))
        for tooth in range(teeth)
        for r, a in one_tooth
    ]


def fish_outline(d: dict) -> list[tuple[float, float]]:
    """Trace the fish at the top of an unturned gear, with its nose pointing clockwise."""
    (length, height), rise = d["fish"], d["fish_radius"]
    # The body is a pointed oval that takes the front three quarters. The forked tail takes the rest.
    body, waist = 0.75 * length, 0.13 * height
    top = []
    for step in range(1, 13):
        t = step / 12
        top.append((length / 2 - body * t, height / 2 * sin(pi * t**0.8) + waist * t))
    tail = [(-length / 2, 0.42 * height), (-0.4 * length, 0)]
    upper = [(length / 2, 0), *top, *tail]
    lower = [(x, -y) for x, y in reversed(upper[1:-1])]
    return [(x, rise + y) for x, y in upper + lower]


def _check_fish(d, outline) -> None:
    """Keep the whole fish on the solid part of the gear and clear of the axle hole."""
    reach = [hypot(x, y) for x, y in outline]
    if not d["bore_radius"] + 0.3 < min(reach) < max(reach) < d["root_radius"]:
        raise ValueError("The fish must stay between the hole and the tooth roots")
    print(f"Fish fit: {min(reach):.2f}–{max(reach):.2f} cm from the axle, tooth roots at {d['root_radius']:g} cm")


def _check_mesh(d: dict, gap: float) -> tuple[float, float]:
    """Check root clearance, overlap and interference through one whole tooth period at one axle distance."""
    # The drawing generator uses the same profile outside Blender.
    from mathutils.geometry import intersect_line_line_2d

    pitch, tip, root = d["pitch_radius"], d["tip_radius"], d["root_radius"]
    base = pitch * cos(radians(d["pressure_degrees"]))
    if not 2 * base < gap < 2 * tip:
        raise ValueError("Gear spacing falls outside the engagement interval")
    working = acos(2 * base / gap)
    overlap = (2 * sqrt(tip**2 - base**2) - gap * sin(working)) / (2 * pi * base / d["teeth"])
    root_gap = gap - tip - root
    if root_gap <= 0 or overlap <= 1:
        raise ValueError("Each engaged tooth requires root clearance and overlap with the following tooth")
    if sqrt(tip**2 - base**2) >= gap * sin(working):
        raise ValueError("The opposing tip must leave the flank before reaching its base circle")

    # Only the sectors inside the other wheel's outer radius can intersect.
    for step in range(61):
        phase = 2 * pi * step / (60 * d["teeth"])
        left, right = tooth_outline(d, phase), tooth_outline(d, pi / d["teeth"] - phase)
        right = [(x + gap, y) for x, y in right]
        left_edges = [(a, b) for a, b in zip(left, left[1:] + left[:1]) if max(a[0], b[0]) >= gap - tip]
        right_edges = [(a, b) for a, b in zip(right, right[1:] + right[:1]) if min(a[0], b[0]) <= tip]
        if any(intersect_line_line_2d(a, b, c, e) for a, b in left_edges for c, e in right_edges):
            raise ValueError(f"Nominal gear outlines interfere at phase {phase:g} rad")
    return root_gap, overlap


def _check_play(d: dict) -> None:
    """Repeat the mesh check with both gears pushed together and pulled apart by the play of their pins."""
    play = 2 * (d["bore_radius"] - d["pin_radius"])
    for shift in (0, -play, play):
        gap = d["centre_spacing"] + shift
        root_gap, overlap = _check_mesh(d, gap)
        print(
            f"Mesh fit: {d['teeth']} teeth each, {gap:g} cm centres, {root_gap:.2f} cm radial tip clearance, "
            f"{overlap:.2f} nominal flank contact ratio, 61 poses clear per tooth period"
        )


def _check_mount(d: dict) -> None:
    """Fit the pins, the row of three gears and the extra fourth gear on the smallest box in the list of supplies."""
    grip = d["board"] + d["box_wall"]
    leg = d["pin_length"] - grip
    if not d["pin_radius"] < d["bore_radius"] < d["pin_head"] / 2 or leg < 1:
        raise ValueError("The pin must turn in the hole, keep its head outside and spread legs of at least 1 cm")
    gap, tip, axis = d["centre_spacing"], d["tip_radius"], d["axle_height"]
    wide, tall = d["smallest_front"]
    side, below, above = wide / 2 - gap - tip, axis - tip, tall - axis - tip
    if min(side, below, above) < 0.5:
        raise ValueError("The three gears must stay inside the front of the box and clear of the table")
    if tall - axis - gap < 0.8 or hypot(gap, gap) <= 2 * tip:
        raise ValueError("The fourth gear needs card around its hole and must clear the green gear")
    print(
        f"Pin fit: {2 * d['bore_radius']:g} cm holes, {2 * d['pin_radius']:g} cm pins through {grip:g} cm of card, "
        f"legs {leg:g} cm long inside the box"
    )
    print(
        f"Box fit at {wide:g} × {tall:g} cm: gears {side:.2f} cm from the sides, {below:.2f} cm above the table and "
        f"{above:.2f} cm below the top edge, fourth hole {tall - axis - gap:g} cm below the top edge"
    )


def _segment_gap(p1, p2, q1, q2) -> float:
    """Measure the shortest distance between two straight tooth centre lines in plan."""

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def to_segment(p, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
        return hypot(a[0] + t * dx - p[0], a[1] + t * dy - p[1])

    if cross(q1, q2, p1) * cross(q1, q2, p2) < 0 and cross(p1, p2, q1) * cross(p1, p2, q2) < 0:
        return 0.0
    return min(to_segment(p1, q1, q2), to_segment(p2, q1, q2), to_segment(q1, p1, p2), to_segment(q2, p1, p2))


def _facing_teeth(count, angle, centre, ring, facing):
    """List the radial tooth centre lines of one star gear on the side that faces its neighbour."""
    inner, tip = ring
    teeth = []
    for tooth in range(count):
        a = angle + 2 * pi * tooth / count
        # A tooth more than 72° away from the line of centres cannot reach the neighbouring teeth.
        if cos(a - facing) > 0.3:
            teeth.append(((centre + inner * cos(a), inner * sin(a)), (centre + tip * cos(a), tip * sin(a))))
    return teeth


def _star_gap(count, spacing, ring, angles) -> float:
    """Return the closest approach between the centre lines of two neighbouring star gears."""
    left = _facing_teeth(count, angles[0], 0, ring, 0)
    right = _facing_teeth(count, angles[1], spacing, ring, pi)
    return min(_segment_gap(*a, *b) for a in left for b in right)


def star_mesh(count: int, spacing: float, ring: tuple[float, float], width: float) -> dict:
    """Turn one star gear through a tooth and find where its equal neighbour can sit at each pose.

    The neighbour starts half a tooth out of phase and turns the other way. At each of 61 poses the
    neighbour is rotated in 0.25° steps both ways until a round tooth of the given width touches.
    The free play is the sum of both rotations. The driven position is the anticlockwise limit, where
    the neighbour rests against the teeth of an anticlockwise driver.
    """
    sweep, step = 2 * pi / count, pi / 720
    clearance, play, rests = inf, 0.0, []
    for pose in range(61):
        turn = sweep * pose / 60
        mirror = pi - turn + sweep / 2
        clearance = min(clearance, _star_gap(count, spacing, ring, (turn, mirror)) - width)
        limits = []
        for sign in (1, -1):
            slack = 0.0
            while slack < sweep and _star_gap(count, spacing, ring, (turn, mirror + sign * slack)) > width:
                slack += step
            limits.append(slack)
        play = max(play, sum(limits))
        rests.append(mirror + limits[0])
    moves = [later - earlier for earlier, later in pairwise(rests)]
    return {"clearance": clearance, "play": degrees(play), "engaged": play < sweep, "reverses": max(moves) < 0}


def _check_star_mesh(d) -> float:
    """Check the toothpick teeth at the nominal spacing and the corners of the placement tolerance."""
    count, width = d["cap_teeth"], d["toothpick_diameter"]
    tip, inner = d["cap_tip_radius"], d["cap_tip_radius"] - d["tooth_length"]
    spread, shift = d["tip_tolerance"], d["spacing_tolerance"]
    gap = d["cap_spacing"]
    cases = [(tip, gap), *product((tip - spread, tip + spread), (gap - shift, gap + shift))]
    worst = 0.0
    for reach, spacing in cases:
        mesh = star_mesh(count, spacing, (inner, reach), width)
        if mesh["clearance"] <= 0 or not mesh["engaged"] or not mesh["reverses"]:
            raise ValueError(f"Toothpick teeth reaching {reach:g} cm jam or slip at {spacing:g} cm spacing")
        worst = max(worst, mesh["play"])
        print(
            f"  Tips {reach:g} cm, axles {spacing:g} cm apart: {mesh['clearance']:.2f} cm closest tooth gap, "
            f"{mesh['play']:.1f}° free play, neighbour turns the opposite way at all 61 poses"
        )
    return worst


def _ring(name, outline, centre, outer_z, thickness, bore, finish):
    """Build a flat board part with a hole concentric to its cut outer boundary."""
    import bpy

    size = len(outline)
    inner = [(bore * x / sqrt(x * x + y * y), bore * y / sqrt(x * x + y * y)) for x, y in outline]
    loops = [outline, inner, inner, outline]
    heights = [outer_z - thickness, outer_z - thickness, outer_z, outer_z]
    points = [(x, y, z) for ring, z in zip(loops, heights) for x, y in ring]
    faces = []
    for layer in range(4):
        here, there = layer * size, ((layer + 1) % 4) * size
        for i in range(size):
            j = (i + 1) % size
            faces.append((here + j, here + i, there + i, there + j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    obj.location.x = centre
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _printed_fish(outline, centre, turn, z, finish) -> None:
    """Lay the fish on the paper face of one gear."""
    import bpy

    spin = [(x * cos(turn) - y * sin(turn), x * sin(turn) + y * cos(turn), 0) for x, y in outline]
    middle = tuple(sum(axis) / len(spin) for axis in zip(*spin))
    size = len(spin)
    mesh = bpy.data.meshes.new("Printed fish")
    mesh.from_pydata([*spin, middle], [], [(size, i, (i + 1) % size) for i in range(size)])
    mesh.update()
    obj = bpy.data.objects.new("Printed fish", mesh)
    obj.location = (centre, 0, z)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _cap_gear(d, cap, place, finishes) -> dict:
    """Build one bottle-cap gear on its clay stand, card square and half cotton bud."""
    from geometry import smooth_cylinder
    from studio import box

    (diameter, height), (x, y, phase) = cap, place
    radius, wall, width = diameter / 2, d["cap_wall"], d["toothpick_diameter"]
    stand, board = d["base_height"], d["board"]
    box("Cap clay stand", (x, y, stand / 2), (d["base_size"], d["base_size"], stand), finishes["clay"], 0.23)
    side = d["cap_support"]
    box("Cap card square", (x, y, stand + board / 2), (side, side, board), finishes["kraft"], 0.02)
    seat = stand + board
    rim = [(radius * cos(a * pi / 32), radius * sin(a * pi / 32)) for a in range(64)]
    skirt = _ring("Cap skirt", rim, x, seat + height - wall, height - wall, radius - wall, finishes["cap"])
    face = _ring("Cap face", rim, x, seat + height, wall, d["cap_hole"] / 2, finishes["cap"])
    skirt.location.y = face.location.y = y
    teeth, middle = [], d["cap_tip_radius"] - d["tooth_length"] / 2
    for tooth in range(d["cap_teeth"]):
        a = phase + 2 * pi * tooth / d["cap_teeth"]
        centre = (x + middle * cos(a), y + middle * sin(a), seat + height + width / 2)
        finish = finishes["mark"] if tooth == 0 else finishes["wood"]
        pick = smooth_cylinder("Toothpick tooth", centre, width / 2, d["tooth_length"], finish, sides=12)
        pick.rotation_euler = (0, pi / 2, a)
        teeth.append(pick)
    (head_width, head_length), stick = d["bud_head"], d["bud_length"] - d["bud_head"][1]
    head_low = seat + height + d["bud_gap"]
    smooth_cylinder("Bud stick", (x, y, head_low - stick / 2), d["bud_diameter"] / 2, stick, finishes["bud"], sides=16)
    smooth_cylinder(
        "Cotton head", (x, y, head_low + head_length / 2), head_width / 2, head_length, finishes["cotton"], sides=24
    )
    return {"face": face, "teeth": teeth, "centre": (x, y), "stick_low": head_low - stick}


def _check_cap_gear(d, cap, built) -> dict:
    """Measure the tooth reach, the glued length, the bud axle and the clearance to the next cap."""
    import bpy
    from geometry import check_length, mesh_extent

    radius, width = cap[0] / 2, d["toothpick_diameter"]
    tip, inner = d["cap_tip_radius"], d["cap_tip_radius"] - d["tooth_length"]
    x, y = built["centre"]
    graph = bpy.context.evaluated_depsgraph_get()
    reach = max(
        hypot(point.x - x, point.y - y)
        for tooth in built["teeth"]
        for point in (tooth.matrix_world @ v.co for v in tooth.evaluated_get(graph).data.vertices)
    )
    check_length("Toothpick tip reach", round(reach, 6), round(hypot(tip, width / 2), 6))
    hole, head = d["cap_hole"] / 2, d["bud_head"][0] / 2
    tight = d["cap_spacing"] - d["spacing_tolerance"] - (tip + d["tip_tolerance"])
    result = {
        "on_face": radius - inner,
        "hub": tight - radius - width / 2,
        "embed": d["base_height"] - built["stick_low"],
        "plane": mesh_extent(built["teeth"][0], 2),
        "face_top": mesh_extent(built["face"], 2)[1],
    }
    if not (
        result["on_face"] >= 0.6
        and inner - width / 2 > head + 0.1
        and 2 * pi * inner / d["cap_teeth"] - width >= 0.1
        and d["bud_diameter"] / 2 < hole < head
        and result["hub"] >= 0.1
        and 0.8 <= result["embed"] <= d["base_height"]
        and cap[0] <= d["cap_support"] < d["cap_spacing"] - d["spacing_tolerance"]
        and isclose(result["plane"][0], result["face_top"], abs_tol=0.00001)
    ):
        raise ValueError(f"The {cap[0]:g} cm cap gear needs a longer glued tooth, a looser bore or more clearance")
    return result


def _cap_gears(d) -> None:
    """Check the optional bottle-cap gears in four-gear rows behind the card gears and hide them from renders."""
    import bpy
    from geometry import mesh_extent
    from studio import material

    print(f"Cap gears: {d['cap_teeth']} toothpick teeth {d['tooth_length']:g} cm long, tips {d['cap_tip_radius']:g} cm")
    worst = _check_star_mesh(d)
    grain = (13, 15, 36)
    finishes = {
        "clay": material("Cap gear clay", (0.20, 0.16, 0.30), (8, 8, 8), 0.012),
        "kraft": material("Cap gear card", (0.72, 0.48, 0.27), grain, 0.012),
        "cap": material("Bottle cap plastic", (0.05, 0.32, 0.75), (30, 30, 30), 0.003, 0.4),
        "wood": material("Toothpick wood", (0.86, 0.72, 0.48), (4, 4, 60), 0.004),
        "mark": material("Marked tooth", (0.88, 0.24, 0.035), (4, 4, 60), 0.004),
        "bud": material("Bud stick", (0.95, 0.95, 0.93), (8, 8, 8), 0.002),
        "cotton": material("Cotton head", (0.98, 0.98, 0.97), (40, 40, 40), 0.02, 0.95),
    }
    before = set(bpy.data.objects)
    gap, half = d["cap_spacing"], pi / d["cap_teeth"]
    for row, cap in enumerate(d["caps"]):
        places = [((i - 1.5) * gap, 14 + 10 * row, i % 2 * half) for i in range(4)]
        built = [_cap_gear(d, cap, place, finishes) for place in places]
        bpy.context.view_layer.update()
        planes = {tuple(round(z, 5) for z in mesh_extent(tooth, 2)) for gear in built for tooth in gear["teeth"]}
        if len(planes) != 1:
            raise ValueError("All toothpick teeth in a row must lie in one plane")
        fit = _check_cap_gear(d, cap, built[0])
        print(
            f"Cap {cap[0]:g} × {cap[1]:g} cm: {fit['on_face']:.2f} cm of each tooth on the cap, "
            f"{d['cap_tip_radius'] - cap[0] / 2:.2f} cm beyond the rim, teeth {fit['plane'][0]:.2f}–{fit['plane'][1]:.2f} cm "
            f"above the table, {fit['hub']:.2f} cm from a tip to the next cap at the tightest spacing, "
            f"bud {fit['embed']:.2f} cm deep in the clay"
        )
    for part in set(bpy.data.objects) - before:
        part.hide_render = True
        part.hide_set(True)
    print(
        f"Cap train: at most {worst:.1f}° free play per contact, so a quarter turn of the first gear "
        f"still turns the third by at least {90 - 2 * worst:.0f}°"
    )


def _shoebox(d: dict, kraft, paper) -> None:
    """Stand the open box on its long side, with its bottom facing the child and the strip glued to it."""
    from studio import box

    wide, deep, tall = d["box"]
    wall = d["box_wall"]
    middle = tall / 2 - d["axle_height"]
    # These parts lie flat like the gears: x along the row, y up the front and z out of the box.
    box("Box front", (0, middle, -wall / 2), (wide, tall, wall), kraft, 0.05)
    for side in (-1, 1):
        box("Box end", (side * (wide - wall) / 2, middle, -deep / 2), (wall, tall, deep), kraft, 0.05)
        box("Box long side", (0, middle + side * (tall - wall) / 2, -deep / 2), (wide, wall, deep), kraft, 0.05)
    long, high = d["strip"]
    box("Paper strip with three dots", (0, 0, 0.01), (long, high, 0.02), paper, 0)


def _split_pin(d: dict, x: float, metal) -> None:
    """Push one pin through a gear and the box and spread its legs flat inside."""
    from geometry import beveled_cylinder, smooth_cylinder
    from studio import box

    front, wall = d["board"] + 0.03, d["box_wall"]
    shaft = front + wall + 0.05
    smooth_cylinder("Pin shaft", (x, 0, front - shaft / 2), d["pin_radius"], shaft, metal, sides=32)
    beveled_cylinder("Pin head", (x, 0, front + 0.06), d["pin_head"] / 2, 0.12, metal)
    leg = d["pin_length"] - d["board"] - wall
    for side in (-1, 1):
        box("Pin leg", (x + side * leg / 2, 0, -wall - 0.04), (leg, 2 * d["pin_radius"], 0.05), metal, 0)


def _paper_gear(d: dict, i: int, finishes: dict):
    """Lay one card gear with its paper, fish and eye on the front of the box."""
    from geometry import smooth_cylinder

    x, phase, bore = (i - 1) * d["centre_spacing"], (i % 2) * pi / d["teeth"], d["bore_radius"]
    board = d["board"]
    gear = _ring("Gear", tooth_outline(d, phase), x, board, board, bore, finishes["kraft"])
    # The paper pattern stays glued on the card, so the coloured face is a thin layer above it.
    face = board + 0.015
    _ring("Glued paper pattern", tooth_outline(d, phase), x, face, 0.014, bore, finishes["papers"][i])
    _printed_fish(fish_outline(d), x, phase, face + 0.012, finishes["fish"][i])
    turned = (0.95, d["fish_radius"] + 0.12)
    eye = (x + turned[0] * cos(phase) - turned[1] * sin(phase), turned[0] * sin(phase) + turned[1] * cos(phase))
    smooth_cylinder("Fish eye", (*eye, face + 0.02), 0.13, 0.012, finishes["white"], sides=24)
    return gear


def assemble() -> None:
    """Pin the gear train to the standing box and measure the fit."""
    import bpy
    from mathutils import Matrix
    from studio import box, dimensions, light, material

    d = dimensions()
    _check_play(d)
    _check_mount(d)
    _check_fish(d, fish_outline(d))
    grain = (13, 15, 36)
    papers = [(0.16, 0.44, 0.80), (0.16, 0.56, 0.26), (0.92, 0.36, 0.09)]
    colours = [(0.008, 0.07, 0.30), (0.006, 0.13, 0.05), (0.45, 0.04, 0.008)]
    white = material("White paper", (0.96, 0.96, 0.94), grain, 0.002)
    finishes = {
        "kraft": material("Corrugated brown card", (0.72, 0.48, 0.27), grain, 0.012),
        "papers": [material(f"Gear {i + 1} paper", tint, grain, 0.004) for i, tint in enumerate(papers)],
        "fish": [material(f"Fish {i + 1} paper print", tint, grain, 0.002) for i, tint in enumerate(colours)],
        "white": white,
    }
    before = set(bpy.data.objects)
    _shoebox(d, material("Shoebox card", (0.80, 0.60, 0.38), grain, 0.006), white)
    wheels = [_paper_gear(d, i, finishes) for i in range(3)]
    metal = material("Brass split pin", (0.78, 0.55, 0.18), (30, 30, 30), 0.002, 0.3)
    for wheel in wheels:
        _split_pin(d, wheel.location.x, metal)

    gap, bore = d["centre_spacing"], d["bore_radius"]
    for wheel in wheels:
        heights = [v.co.z for v in wheel.data.vertices]
        hole = min(v.co.xy.length for v in wheel.data.vertices)
        if not (isclose(min(heights), 0, abs_tol=0.00001) and isclose(hole, bore, abs_tol=0.00001)):
            raise ValueError("Every gear must lie flat against the box and turn freely on its pin")
    if not all(isclose(b.location.x - a.location.x, gap, abs_tol=0.00001) for a, b in pairwise(wheels)):
        raise ValueError("The same adjacent centre spacing is required in both arrangements")

    # Stand the finished toy up, so the gears face the child.
    bpy.context.view_layer.update()
    stand = Matrix.Translation((0, 0, d["axle_height"])) @ Matrix.Rotation(pi / 2, 4, "X")
    for part in set(bpy.data.objects) - before:
        part.matrix_world = stand @ part.matrix_world

    _cap_gears(d)
    table = material("Deep blue work table", (0.10, 0.21, 0.26), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (180, 160, 2), table, 0.2)
    light((-18, -30, 30), (0, 0, 8), 11000, 16)
    light((20, -24, 14), (0, 0, 8), 4900, 12)
