"""Build the shoebox solar oven and the control sheet beside it on a garden table.

Purpose: Check the lid overlap, the floor lining, the film overlap, the reflected light from the upright lid,
    direct sun on the chocolate inside and a gap between the box and the control square.
Scope: Work in centimetres from the prepared geometry. The sun shines from the front over the open box. The lid
    stands upright behind the back wall with its foil facing forwards. Light is treated as straight rays from a
    sun at the listed elevations. The view freezes the start of a run. It does not simulate temperature,
    softening, wind or the stretch of the film.
Usage: Run make model solar-oven-box or make render solar-oven-box from the project root.
Outputs: Print measurements and leave the oven, the control and a garden table in the shared Blender studio.
Failure: Reject a short lid overlap, paper that does not fit, film too small, reflected light missing the box,
    a shaded chocolate square or a control too close to the box.
Used by: The studio for the solar oven card and the chapter preview.
"""

from math import atan2, cos, radians, sin, sqrt, tan

import bpy
from garden import picnic_table
from geometry import mesh_bounds
from mathutils import Vector
from studio import box, dimensions, material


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


def _lid(d, card, foil):
    """Stand the lid behind the back wall, foil forwards, with its lower edge overlapping the wall."""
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
    (_, _), (y0, _), (z0, z1) = mesh_bounds(sheet)
    _close("Foil against the back wall", y0, back)
    _close("Lid overlap", height - z0, overlap)
    _close("Lid face height", z1 - z0, width)
    mesh_bounds(panel)
    return top - height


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
    rise = _lid(d, card, foil)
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
    picnic_table(0, d["table_rear"])
    scene_elevation = _sun(d)
    print(f"Lid rises {rise:g} cm above the rim, overlapping the back wall by {d['lid_overlap']:g} cm")
    print(f"Black paper folds {fold:.1f} cm up the front wall; chocolate top {clearance:.2f} cm below the film")
    print(f"Film overlap: ends {side:g} cm, front {front:g} cm, back {back:g} cm")
    for elevation, share, shadow in zip(d["sun_elevations"], shares, shadows):
        print(
            f"Sun {elevation}°: {share:.0%} of the foil reflects into the box, "
            f"wall shadow ends at {shadow:.2f} cm, chocolate front edge at {front_edge:.2f} cm"
        )
    print(f"Control sheet {gap:.2f} cm beside the lid, square top {control[2][1]:.2f} cm above the table")
    print(f"Scene sun elevation {scene_elevation * 180 / 3.141592653589793:.1f}°")
