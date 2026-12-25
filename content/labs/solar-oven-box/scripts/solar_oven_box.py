"""Build the shoebox solar oven and the control sheet beside it on a garden table.

Purpose: Check the lid overlap, the floor lining, the film overlap, the reflected light from the upright lid,
    direct sun on the chocolate inside, the folded prop behind the lid and a gap between the box and the
    control square.
Scope: Work in centimetres from the prepared geometry. The sun shines from the front over the open box. The lid
    stands upright behind the back wall with its foil facing forwards. Light is treated as straight rays from a
    sun at the listed elevations. The view freezes the start of a run. It does not simulate temperature,
    softening, wind or the stretch of the film.
Usage: Run make model solar-oven-box or make render solar-oven-box from the project root.
Outputs: Print measurements and leave the oven, the control and a garden table in the shared Blender studio.
Failure: Reject a short lid overlap, paper that does not fit, film too small, reflected light missing the box,
    a shaded chocolate square, a prop that misses the lid or touches its rim, or a control too close to the box.
    Reject an optional bottle trough that leaves the floor, touches the middle square, the end wall or the film,
    or catches too little extra sunlight on its square.
Used by: The studio for the solar oven card and the chapter preview.

The optional trough is half of a bottle's straight side, lined with foil and laid on the black paper beside the
middle square, its length pointing at the lid. It is modelled for the narrowest and widest bottle and hidden from the
render, so the opening image still shows the card build. Its light check is a straight-ray trace across the trough.
"""

from math import atan2, cos, pi, radians, sin, sqrt, tan

import bpy
from garden import picnic_table
from geometry import check_length, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, material

#: Rays traced across the trough opening for each bottle.
TRACE_SAMPLES = 2000
#: Positions along the trough square where the trace checks the front wall and the cut end of the trough.
TRACE_ROWS = 100
#: Reflections followed inside the trough before a ray is dropped.
MAX_BOUNCES = 4
#: Smallest gap between the trough rim and the cling film.
TROUGH_FILM_GAP = 1.0
#: Smallest height of the side sight line above the trough rim, so the rim does not hide the trough square.
SIGHT_CLEARANCE = 0.5


def _close(label, measured, expected, tolerance=0.01):
    """Compare a measured length with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _shoebox(d, card):
    """Build the open box with its floor on the table top; return the inner half sizes."""
    length, depth, height = d["box"]
    w = d["wall"]
    box("Floor", (0, 0, w / 2), (length, depth, w), card, 0.05)
    for y in (-(depth - w) / 2, (depth - w) / 2):
        box("Long wall", (0, y, height / 2), (length, w, height), card, 0.05)
    for x in (-(length - w) / 2, (length - w) / 2):
        box("End wall", (x, 0, height / 2), (w, depth - 2 * w, height), card, 0.05)
    return length / 2 - w, depth / 2 - w


def _lid(d, card, foil, tape):
    """Stand the lid behind the back wall, foil forwards, and tape it along the whole joint."""
    length, width, rim = d["lid"]
    depth, height, w = d["box"][1], d["box"][2], d["wall"]
    overlap = d["lid_overlap"]
    if not 3 <= overlap <= height / 2:
        raise ValueError("The lid must overlap the back wall by 3 cm up to half the wall height")
    back = depth / 2
    bottom, top = height - overlap, height - overlap + width
    face = back + d["foil"]
    sheet = box("Foil", (0, back + d["foil"] / 2, (bottom + top) / 2), (length, d["foil"], width), foil, 0)
    panel = box("Lid", (0, face + w / 2, (bottom + top) / 2), (length, w, width), card, 0.05)
    for z in (bottom + w / 2, top - w / 2):
        box("Lid rim", (0, face + w + rim / 2, z), (length, rim, w), card, 0.05)
    for x in (-(length - w) / 2, (length - w) / 2):
        box("Lid rim", (x, face + w + rim / 2, (bottom + top) / 2), (w, rim, width), card, 0.05)
    # One long strip runs along the joint: up the foil, over the rim and down the inside of the back wall.
    strip, half = d["hinge_tape"]
    if strip > d["box"][0] - 2 * w:
        raise ValueError("The long strip must fit between the end walls")
    box("Hinge tape on the foil", (0, back - 0.02, height + half / 2), (strip, 0.02, half), tape, 0)
    box("Hinge tape over the rim", (0, back - w / 2, height + 0.02), (strip, w, 0.02), tape, 0)
    box("Hinge tape on the wall", (0, back - w - 0.01, height - half / 2), (strip, 0.02, half), tape, 0)
    (_, _), (y0, _), (z0, z1) = mesh_bounds(sheet)
    _close("Foil against the back wall", y0, back)
    _close("Lid overlap", height - z0, overlap)
    _close("Lid face height", z1 - z0, width)
    mesh_bounds(panel)
    return top - height


def _prop(d: dict, card: bpy.types.Material, tape: bpy.types.Material) -> tuple[float, float, float]:
    """Fold the strip into a closed triangle between the back wall, the table and the back of the lid.

    Args:
        d: Lab dimensions in centimetres.
        card: Material for the cardboard strip.
        tape: Material for the two pieces of tape.

    Returns:
        The height of the top fold, the lean of the sloping part from upright in degrees and the gap to the lid rim.

    Raises:
        ValueError: If the strip is not as long as the box, misses the lid or comes too close to its lower rim.

    Examples:
        >>> _prop(d, card, tape)  # doctest: +SKIP
        (16.28, 25.3, 0.95)
    """
    wall_tab, foot, slope, lid_tab = d["prop"]
    t, width = d["prop_thickness"], d["prop_width"]
    check_length("Prop strip", wall_tab + foot + slope + lid_tab, d["box"][0])
    wall = d["box"][1] / 2
    panel = d["foil"] + d["wall"]
    bottom = d["box"][2] - d["lid_overlap"]
    run = foot - panel
    top = sqrt(slope**2 - run**2)
    if not bottom + d["wall"] < top < bottom + d["lid"][1] - d["wall"] - lid_tab:
        raise ValueError("The top of the prop must land on the back of the lid, between its rims")
    lean = atan2(run, top)
    # The outer face of the sloping part passes the outer edge of the lower rim; the cardboard lies on its inner side.
    rim = panel + d["lid"][2]
    gap = (foot - rim) * cos(lean) - bottom * sin(lean) - t
    if gap < d["prop_gap_min"]:
        raise ValueError(f"The prop passes only {gap:.2f} cm from the lower rim of the lid")
    box("Prop wall tab", (0, wall + t / 2, wall_tab / 2), (width, t, wall_tab), card, 0)
    box("Prop foot", (0, wall + foot / 2, t / 2), (width, foot, t), card, 0)
    box("Prop lid tab", (0, wall + panel + t / 2, top + lid_tab / 2), (width, t, lid_tab), card, 0)
    leg = box("Prop slope", (0, 0, 0), (width, t, slope), card, 0)
    middle = (wall + (panel + foot) / 2 - cos(lean) * t / 2, top / 2 - sin(lean) * t / 2)
    leg.location = (0, *middle)
    leg.rotation_euler = (lean, 0, 0)
    bpy.context.view_layer.update()
    (_, _), (_, far), (low, _) = mesh_bounds(leg)
    _close("Prop reach behind the box", far, wall + foot, 0.05)
    _close("Prop on the table", low, 0, 0.2)
    for y, z in ((wall + t + 0.01, wall_tab / 2), (wall + panel + t + 0.01, top + lid_tab / 2)):
        box("Prop tape", (0, y, z), (width + 3, 0.02, 2), tape, 0)
    return top, lean * 180 / pi, gap


def _lining(d, half_x, half_y, black):
    """Lay the A4 sheet on the floor and fold its extra width up the inside of the front wall."""
    long, short = d["paper"]
    t, w, height = d["paper_thickness"], d["wall"], d["box"][2]
    fold = short - 2 * half_y
    if long > 2 * half_x or not 0 < fold < height / 2:
        raise ValueError("The black sheet must fit the floor and fold less than half way up the front wall")
    box("Black paper", (0, 0, w + t / 2), (long, 2 * half_y, t), black, 0)
    box("Black paper fold", (0, -half_y + t / 2, w + fold / 2), (long, t, fold), black, 0)
    return w + t, fold


def _chocolate(name, d, x, y, z, brown):
    """Place one square flat on the black paper and return its bounds."""
    sx, sy, sz = d["chocolate"]
    square = box(name, (x, y, z + sz / 2), (sx, sy, sz), brown, 0.08)
    return mesh_bounds(square)


def _film(d, half_x, half_y, clear, tape):
    """Stretch the film over the opening: down the front and end walls, back edge on the foil."""
    long, wide = d["film"]
    length, depth, height = d["box"]
    side = (long - length) / 2
    front = back = (wide - depth) / 2
    if min(side, front, back) < d["film_min_overlap"]:
        raise ValueError("The film must overlap the opening on every side")
    t = 0.01
    box("Film", (0, 0, height + t / 2), (length, depth, t), clear, 0)
    box("Film front", (0, -depth / 2 - t / 2, height - front / 2), (length, t, front), clear, 0)
    for s in (-1, 1):
        box("Film end", (s * (length / 2 + t / 2), 0, height - side / 2), (t, depth, side), clear, 0)
        box("Tape", (s * 9, -depth / 2 - 0.03, height - front / 2), (4, 0.05, front + 1), tape, 0)
    box("Film back", (0, depth / 2 + d["foil"] + t, height + back / 2), (length, t, back), clear, 0)
    return side, front, back


def _reflection(d, rise):
    """Return the share of the foil above the rim whose reflected sunlight enters the opening."""
    reach = d["box"][1] / 2 + d["box"][1] / 2 - d["wall"]
    shares = []
    for elevation in d["sun_elevations"]:
        share = min(1.0, reach * tan(radians(elevation)) / rise)
        if share < d["reflection_min"]:
            raise ValueError(f"At {elevation}° only {share:.0%} of the lid reflects into the box")
        shares.append(share)
    return shares


def _sunlit(d, half_y, floor, chocolate):
    """Check that direct sun over the front wall reaches the whole chocolate square."""
    front_edge = chocolate[1][0]
    lit = []
    for elevation in d["sun_elevations"]:
        shadow = -half_y + (d["box"][2] - floor) / tan(radians(elevation))
        if shadow > front_edge:
            raise ValueError(f"At {elevation}° the front wall shades the chocolate")
        lit.append(shadow)
    return front_edge, lit


def _control(d, brown, black):
    """Fold the second sheet in half beside the box and put the control square at its centre."""
    long, short = d["paper"]
    w, h = short, long / 2
    x = d["control_x"]
    gap = x - w / 2 - d["lid"][0] / 2
    if gap < d["control_gap_min"]:
        raise ValueError("Keep the control sheet clear of the box and its shadow")
    t = 2 * d["paper_thickness"]
    box("Control paper", (x, 0, t / 2), (w, h, t), black, 0)
    bounds = _chocolate("Control chocolate", d, x, 0, t, brown)
    return gap, bounds


def _sun(d):
    """Aim the garden sun from the front of the oven at the scene elevation."""
    elevation = radians(d["scene_sun"])
    direction = Vector((0.25, cos(elevation), -sin(elevation))).normalized()
    for obj in bpy.data.objects:
        if obj.type == "LIGHT" and obj.data.type == "SUN":
            obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
            obj.location = (-20, -120, 160)
    return atan2(-direction.z, sqrt(direction.x**2 + direction.y**2))


def _half_bottle(name: str, d: dict, diameter: float, floor: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Lay half of the bottle's straight side open side up on the black paper, its length pointing at the lid.

    Args:
        name: Blender object name.
        d: Lab dimensions in centimetres.
        diameter: Outer bottle diameter.
        floor: Height of the black paper top.
        surface: Material for the foil-lined plastic.

    Returns:
        The open-ended half shell with its outer, inner and cut-edge faces.

    Examples:
        >>> trough = _half_bottle("Bottle trough", d, 8, 0.33, foil)  # doctest: +SKIP
    """
    radius, wall = diameter / 2, d["bottle_wall"]
    back = d["box"][1] / 2 - d["wall"] - d["trough_back_gap"]
    front = back - d["trough_length"]
    axis, sides = floor + radius, 48
    arc = [pi + pi * i / sides for i in range(sides + 1)]
    profile = [(d["trough_x"] + radius * cos(a), axis + radius * sin(a)) for a in arc]
    profile += [(d["trough_x"] + (radius - wall) * cos(a), axis + (radius - wall) * sin(a)) for a in reversed(arc)]
    count = len(profile)
    vertices = [(x, y, z) for y in (front, back) for x, z in profile]
    faces = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, vertices, faces, surface)


def _square_hits(point: tuple, ray: tuple, square: tuple) -> list[float]:
    """Return the distances at which a ray meets the top or a side of the square in the trough cross-section.

    Args:
        point: Start of the ray, across and up from the trough axis.
        ray: Unit direction of the ray.
        square: Half width, bottom and top of the square.

    Returns:
        Positive distances to the square's top and side faces.

    Examples:
        >>> _square_hits((0.0, 0.0), (0.0, -1.0), (1.2, -3.8, -3.1))
        [3.1]
    """
    half, bottom, top = square
    hits = []
    for side in (-half, half):
        if abs(ray[0]) > 1e-12:
            t = (side - point[0]) / ray[0]
            if t > 1e-6 and bottom <= point[1] + t * ray[1] <= top:
                hits.append(t)
    if abs(ray[1]) > 1e-12:
        t = (top - point[1]) / ray[1]
        if t > 1e-6 and -half <= point[0] + t * ray[0] <= half:
            hits.append(t)
    return hits


def _mirror_hit(point: tuple, ray: tuple, radius: float) -> float | None:
    """Return the distance to the foil below the rim along a ray, or None if the ray leaves the trough.

    Args:
        point: Start of the ray, across and up from the trough axis.
        ray: Unit direction of the ray.
        radius: Inner radius of the foil.

    Returns:
        Distance to the next foil hit below the rim.

    Examples:
        >>> _mirror_hit((0.0, 0.0), (0.0, -1.0), 4.0)
        4.0
    """
    b = point[0] * ray[0] + point[1] * ray[1]
    disc = b * b - (point[0] ** 2 + point[1] ** 2 - radius**2)
    if disc < 0:
        return None
    hits = [t for t in (-b - sqrt(disc), -b + sqrt(disc)) if t > 1e-6 and point[1] + t * ray[1] <= 1e-9]
    return min(hits) if hits else None


def _trace_trough(radius: float, square: tuple) -> list[tuple[float, float, float]]:
    """Trace sunlight down the trough cross-section and keep the rays that end on the square.

    With the trough pointing at the sun, each ray falls straight down in the cross-section and moves towards the lid
    in proportion to its path, so one cross-section trace serves every sun elevation.

    Args:
        radius: Inner radius of the foil.
        square: Half width, bottom and top of the square, measured from the trough axis.

    Returns:
        For each ray that reaches the square: its offset across the opening, the path from the rim to its first foil
        hit (zero for direct light) and its whole path from the rim to the square.

    Examples:
        >>> len(_trace_trough(4.0, (1.2, -3.82, -3.12))) > 0  # doctest: +SKIP
        True
    """
    landed = []
    for i in range(TRACE_SAMPLES):
        offset = -radius + (i + 0.5) * 2 * radius / TRACE_SAMPLES
        point, ray, path, first = (offset, 0.0), (0.0, -1.0), 0.0, 0.0
        for _ in range(MAX_BOUNCES + 1):
            to_square = min(_square_hits(point, ray, square), default=None)
            to_foil = _mirror_hit(point, ray, radius)
            if to_square is not None and (to_foil is None or to_square < to_foil):
                landed.append((offset, first, path + to_square))
                break
            if to_foil is None:
                break
            point = (point[0] + to_foil * ray[0], point[1] + to_foil * ray[1])
            normal = (-point[0] / radius, -point[1] / radius)
            dot = 2 * (ray[0] * normal[0] + ray[1] * normal[1])
            ray = (ray[0] - dot * normal[0], ray[1] - dot * normal[1])
            path += to_foil
            first = first or path
    return landed


def _trough_gain(d: dict, rays: list, radius: float, elevation: float, ends: tuple) -> float:
    """Return the width of sunlight landing on the trough square, averaged along the square.

    Args:
        d: Lab dimensions in centimetres.
        rays: Rays that reach the square, from the cross-section trace.
        radius: Inner radius of the foil.
        elevation: Sun elevation in degrees.
        ends: Height of the trough rim above the table and the position of the trough's front end.

    Returns:
        Width in centimetres of the sunbeam that reaches the square.

    Examples:
        >>> round(_trough_gain(d, rays, 3.97, 55, (4.33, -6.1)), 2)  # doctest: +SKIP
        5.5
    """
    rim, front_end = ends
    slope = tan(radians(elevation))
    inner_front = -(d["box"][1] / 2 - d["wall"])
    rim_to_film = d["box"][2] - rim
    near = d["chocolate_y"] - d["chocolate"][1] / 2
    step = 2 * radius / TRACE_SAMPLES
    lit = 0.0
    for row in range(TRACE_ROWS):
        y = near + (row + 0.5) * d["chocolate"][1] / TRACE_ROWS
        for _, first, whole in rays:
            entry = y - (whole + rim_to_film) / slope
            foil = y - (whole - first) / slope
            if entry >= inner_front and (first == 0 or foil >= front_end):
                lit += step
    return lit / TRACE_ROWS


def _bottle_trough(d: dict, floor: float, middle: list, finishes: tuple) -> None:
    """Check the optional bottle trough for the narrowest and widest bottle, then hide it from the render.

    Args:
        d: Lab dimensions in centimetres.
        floor: Height of the black paper top.
        middle: Bounds of the middle square on the black paper.
        finishes: Materials for the foil-lined trough and the chocolate.

    Raises:
        ValueError: If the trough leaves the floor, comes too close to the middle square, the end wall or the film,
            or its square catches too little sunlight.

    Examples:
        >>> _bottle_trough(d, 0.33, chocolate, (foil, brown))  # doctest: +SKIP
    """
    foil, brown = finishes
    length, depth, height = d["box"]
    inside_x, inside_y = length / 2 - d["wall"], depth / 2 - d["wall"]
    check_length("Marking strip", d["marking_strip"][0], d["trough_length"])
    for diameter in d["bottle_diameters"]:
        trough = _half_bottle("Bottle trough", d, diameter, floor, foil)
        (x0, x1), (y0, y1), (z0, z1) = mesh_bounds(trough)
        _close("Trough on the black paper", z0, floor, 1e-4)
        gap, end = x0 - middle[0][1], inside_x - x1
        if min(gap, end) < d["trough_gap_min"] or y0 < -inside_y or y1 > inside_y:
            raise ValueError("Keep the trough on the floor, clear of the middle square and the end wall")
        if height - z1 < TROUGH_FILM_GAP:
            raise ValueError("Keep the trough rim below the film")
        inner = diameter / 2 - d["bottle_wall"]
        sx, sy, sz = d["chocolate"]
        # The flat square rests on its two lower edges, where the foil is as wide as the square.
        rest = sqrt(inner**2 - (sx / 2) ** 2)
        piece = box(
            "Trough chocolate", (d["trough_x"], d["chocolate_y"], z1 - rest + sz / 2), (sx, sy, sz), brown, 0.08
        )
        square = mesh_bounds(piece)
        if square[2][1] >= z1 or square[1][0] < y0:
            raise ValueError("The trough square must lie inside the trough, below its rim")
        angle, over_rim = _side_view(d, square, (x1, z1))
        rays = _trace_trough(inner, (sx / 2, -rest, -rest + sz))
        gains = [_trough_gain(d, rays, inner, e, (z1, y0)) for e in d["sun_elevations"]]
        for part in (trough, piece):
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Bottle trough {diameter} cm: {x1 - x0:.2f} cm wide, {y1 - y0:.2f} cm long from {y0:.2f} to {y1:.2f} cm, "
            f"rim {height - z1:.2f} cm below the film, {gap:.2f} cm from the middle square, {end:.2f} cm from the "
            f"end wall; the square rests {z1 - rest - floor:.2f} cm above the paper on the foil and is seen from the "
            f"side {angle:.1f}° below horizontal over the end wall, {over_rim:.2f} cm above the trough rim"
        )
        for elevation, width in zip(d["sun_elevations"], gains, strict=True):
            ratio = width / d["chocolate"][0]
            if ratio < d["trough_gain_min"]:
                raise ValueError(f"At {elevation}° the trough square catches only {ratio:.2f} times the direct light")
            print(f"  Sun {elevation}°: {width:.2f} cm of sunbeam lands on the trough square, {ratio:.2f} times 2.4 cm")


def _side_view(d: dict, square: list, rim: tuple) -> tuple[float, float]:
    """Check that the child can see the trough square from the side, looking down over the nearest end wall.

    Args:
        d: Lab dimensions in centimetres.
        square: Bounds of the trough square.
        rim: Outer edge of the trough nearest that end wall, across and up.

    Returns:
        The sight line's angle below horizontal in degrees and its height above the trough rim in centimetres.

    Raises:
        ValueError: If the trough rim hides the square from the side.

    Examples:
        >>> _side_view(d, square, (12.5, 4.33))  # doctest: +SKIP
        (58.4, 1.5)
    """
    length, _, height = d["box"]
    wall_x = length / 2 - d["wall"]
    near_x, top = square[0][1], square[2][1]
    over_rim = top + (height - top) / (wall_x - near_x) * (rim[0] - near_x) - rim[1]
    if over_rim < SIGHT_CLEARANCE:
        raise ValueError("Seen from the side over the end wall, the trough rim hides its square")
    return atan2(height - top, wall_x - near_x) * 180 / pi, over_rim


def assemble() -> None:
    """Check the oven and the control at the start of a run, then set them on a sunny garden table."""
    d = dimensions()
    card = material("Shoebox card", (0.72, 0.5, 0.3), (6, 6, 6), 0.01)
    foil = material("Kitchen foil", (0.82, 0.84, 0.86), (40, 40, 40), 0.004, 0.22)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    black = material("Black paper", (0.03, 0.03, 0.035), (20, 20, 20), 0.002, 0.8)
    brown = material("Milk chocolate", (0.3, 0.14, 0.06), (12, 12, 12), 0.002, 0.35)
    clear = material("Cling film", (0.9, 0.95, 1.0), (30, 30, 30), 0.001, 0.05)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 1
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    half_x, half_y = _shoebox(d, card)
    rise = _lid(d, card, foil, tape)
    fold_height, lean, rim_gap = _prop(d, card, tape)
    floor, fold = _lining(d, half_x, half_y, black)
    chocolate = _chocolate("Chocolate", d, 0, d["chocolate_y"], floor, brown)
    clearance = d["box"][2] - chocolate[2][1]
    if clearance < d["box"][2] / 2:
        raise ValueError("Keep the chocolate well below the film")
    if chocolate[1][1] > half_y - 1:
        raise ValueError("Keep the chocolate off the back wall")
    side, front, back = _film(d, half_x, half_y, clear, tape)
    shares = _reflection(d, rise)
    front_edge, shadows = _sunlit(d, half_y, floor, chocolate)
    gap, control = _control(d, brown, black)
    # The optional trough lies beside the middle square in the same oven, so it stays out of the opening render.
    _bottle_trough(d, floor, chocolate, (foil, brown))
    picnic_table(0, d["table_rear"])
    scene_elevation = _sun(d)
    print(f"Lid rises {rise:g} cm above the rim, overlapping the back wall by {d['lid_overlap']:g} cm")
    print(
        f"Prop: top fold {fold_height:.2f} cm above the table, sloping part leans {lean:.1f}° from upright, "
        f"{rim_gap:.2f} cm clear of the lid rim, foot {d['prop'][1]:g} cm behind the box"
    )
    print(f"Black paper folds {fold:.1f} cm up the front wall; chocolate top {clearance:.2f} cm below the film")
    print(f"Film overlap: ends {side:g} cm, front {front:g} cm, back {back:g} cm")
    for elevation, share, shadow in zip(d["sun_elevations"], shares, shadows):
        print(
            f"Sun {elevation}°: {share:.0%} of the foil reflects into the box, "
            f"wall shadow ends at {shadow:.2f} cm, chocolate front edge at {front_edge:.2f} cm"
        )
    print(f"Control sheet {gap:.2f} cm beside the lid, square top {control[2][1]:.2f} cm above the table")
    print(f"Scene sun elevation {scene_elevation * 180 / 3.141592653589793:.1f}°")
