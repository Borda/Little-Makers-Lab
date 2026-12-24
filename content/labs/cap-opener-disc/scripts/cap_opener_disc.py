"""Model a bottle cap with a star-cut card disc and check all three disc sizes on the same cap.

Purpose: Check the ring left around the cap, the tab height, the tape wrap, the clearance above the neck ring
    and the bottle shoulder, and the card sheet for the 4, 8 and 12 cm discs.
Scope: Work in centimetres from the prepared geometry. Treat the bottle as cylinders and a cone, the cap as a
    plain cylinder and each folded tab as a flat triangle standing against the cap. The child pushes the disc
    down until the tab tips reach the top of the cap. Geometry does not establish thread friction, the closing
    torque, tab grip, finger force or the number of fingers a child needs.
Usage: Run make model cap-opener-disc or make render cap-opener-disc from the project root.
Outputs: Print measurements and leave the bottle with the 12 cm disc and two spare discs on the table.
Failure: Reject a ring narrower than the minimum, tabs taller than the cap, short tape, a disc touching the neck
    ring or the shoulder, or a card sheet too small for the three discs.
Used by: The studio for the bottle cap opener card and the chapter preview.
"""

from itertools import combinations
from math import cos, hypot, pi, sin

import bpy
from geometry import check_length, flat_disc, mesh_bounds, mesh_object, smooth_cylinder
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _tube(name, x, y, z0, z1, r_in, r_out, finish, sides=96):
    """Build a hollow cylinder; a short one is a disc with a hole, a thin one a tape band."""
    vertices = []
    for z in (z0, z1):
        for r in (r_in, r_out):
            vertices += [(x + r * cos(2 * pi * i / sides), y + r * sin(2 * pi * i / sides), z) for i in range(sides)]
    faces = []
    for i in range(sides):
        j = (i + 1) % sides
        bi, bo, ti, to = 0, sides, 2 * sides, 3 * sides
        faces += [(bi + i, bi + j, bo + j, bo + i), (ti + i, to + i, to + j, ti + j)]
        faces += [(bo + i, bo + j, to + j, to + i), (bi + i, ti + i, ti + j, bi + j)]
    return mesh_object(name, vertices, faces, finish)


def _bottle(d):
    """Stand the empty bottle on the table and return the height of the neck ring top and the cap bottom."""
    x = d["bottle_x"]
    pet = material("Pale PET", (0.74, 0.86, 0.9), (9, 9, 9), 0.002, 0.18)
    body = d["body_height"]
    smooth_cylinder("Bottle body", (x, 0, body / 2), d["bottle_radius"], body, pet, sides=96)
    bpy.ops.mesh.primitive_cone_add(
        vertices=96,
        radius1=d["bottle_radius"],
        radius2=d["neck_radius"],
        depth=d["shoulder_height"],
        location=(x, 0, body + d["shoulder_height"] / 2),
    )
    shoulder = bpy.context.object
    shoulder.name = "Shoulder"
    shoulder.data.materials.append(pet)
    top = body + d["shoulder_height"]
    smooth_cylinder("Neck", (x, 0, top + d["neck_height"] / 2), d["neck_radius"], d["neck_height"], pet, sides=64)
    ring_top = top + d["neck_height"] + d["ring_height"]
    smooth_cylinder(
        "Neck ring", (x, 0, ring_top - d["ring_height"] / 2), d["ring_radius"], d["ring_height"], pet, sides=64
    )
    blue = material("Blue cap", (0.05, 0.32, 0.7), (16, 16, 16), 0.004, 0.45)
    cap_bottom = ring_top + d["band_height"]
    band = (x, 0, ring_top + d["band_height"] / 2)
    smooth_cylinder("Tamper band", band, d["band_radius"], d["band_height"], blue, sides=64)
    cap = smooth_cylinder(
        "Cap", (x, 0, cap_bottom + d["cap_height"] / 2), d["cap_radius"], d["cap_height"], blue, sides=64
    )
    (_, _), (y0, y1), _ = mesh_bounds(cap)
    check_length("Cap width", round(y1 - y0, 4), 2 * d["cap_radius"])
    ink = material("Pen line", (0.03, 0.03, 0.05), (10, 10, 10), 0.001)
    mark = d["mark_width"]
    box("Neck line", (x, -d["neck_radius"] - 0.01, top + d["neck_height"] / 2), (mark, 0.03, d["neck_height"]), ink, 0)
    return ring_top, cap_bottom


def _fitted_disc(d, diameter, ring_top, cap_bottom, card, tape):
    """Fit one disc over the cap with its tabs standing up and taped; check every clearance and print them."""
    x, r_cap, n = d["bottle_x"], d["cap_radius"], d["slits"]
    ring = diameter / 2 - r_cap
    if ring < d["ring_min"]:
        raise ValueError(f"{diameter:g} cm disc leaves only {ring:.2f} cm of card around the cap")
    tab = r_cap * cos(pi / n)
    cap_top = cap_bottom + d["cap_height"]
    disc_top = cap_top - tab
    if disc_top < cap_bottom:
        raise ValueError("The tabs are taller than the cap")
    disc_bottom = disc_top - d["card"]
    gap = disc_bottom - ring_top
    if gap < d["ring_gap_min"]:
        raise ValueError(f"{diameter:g} cm disc rubs the neck ring ({gap:.2f} cm)")
    shoulder_top = d["body_height"] + d["shoulder_height"]
    slope = d["shoulder_height"] / (d["bottle_radius"] - d["neck_radius"])
    shoulder_at_hole = shoulder_top - (r_cap - d["neck_radius"]) * slope
    if disc_bottom - shoulder_at_hole < d["shoulder_clear"]:
        raise ValueError("Leave room above the shoulder for the disc")
    parts = [_tube(f"Disc {diameter:g} cm", x, 0, disc_bottom, disc_top, r_cap, diameter / 2, card)]
    r_tab = r_cap + d["card"] / 2
    half = r_cap * sin(pi / n)
    for i in range(n):
        a = 2 * pi * (i + 0.5) / n
        c, s = cos(a), sin(a)
        corners = [(-half, disc_top), (half, disc_top), (0, disc_top + tab)]
        verts = [(x + r_tab * c - t * s, r_tab * s + t * c, z) for t, z in corners]
        parts.append(mesh_object("Tab", verts, [(0, 1, 2)], card))
    if d["tape_width"] > tab:
        raise ValueError("The tape must fit on the tabs")
    r_tape = r_cap + d["card"] + 0.02
    overlap = d["tape_length"] - 2 * pi * r_tape
    if overlap < d["tape_overlap"]:
        raise ValueError(f"Tape overlaps only {overlap:.2f} cm round the tabs")
    mid = disc_top + tab / 2
    parts.append(_tube("Tape", x, 0, mid - d["tape_width"] / 2, mid + d["tape_width"] / 2, r_tape - 0.03, r_tape, tape))
    print(
        f"{diameter:g} cm disc: ring {ring:.2f} cm, tabs {tab:.2f} cm, rim {diameter / 2 / r_cap:.2f}x cap radius, "
        f"{gap:.2f} cm above neck ring, {disc_bottom - shoulder_at_hole:.2f} cm above shoulder, tape overlap {overlap:.2f} cm"
    )
    return parts


def _spare(d, x, y, diameter, card, ink):
    """Lay a cut disc flat on the mat with its star slits drawn."""
    flat_disc(f"Spare disc {diameter:g} cm", (x, y, d["card"] / 2), diameter / 2, d["card"], card)
    for i in range(d["slits"]):
        a = 2 * pi * i / d["slits"]
        r = d["cap_radius"] / 2
        slit = box("Slit", (x + r * cos(a), y + r * sin(a), d["card"] + 0.005), (d["cap_radius"], 0.06, 0.01), ink, 0)
        slit.rotation_euler[2] = a
    half = diameter / 2
    if abs(x) + half > d["mat_width"] / 2 or abs(y) + half > d["mat_depth"] / 2:
        raise ValueError("Keep the spare discs on the mat")


def _check_sheet(d):
    """Check that the discs on the printed sheet stay apart and inside the paper."""
    width, height = d["sheet"]
    margin = d["sheet_margin"]
    discs = [(x, y, size / 2) for (x, y), size in zip(d["sheet_centres"], d["discs"], strict=True)]
    left, top = d["sheet_origin"]
    for x, y, r in discs:
        if min(left + x - r, top + y - r, width - left - x - r, height - top - y - r) < margin:
            raise ValueError("Keep every disc inside the printed sheet")
    gaps = [hypot(x - u, y - v) - r - q for (x, y, r), (u, v, q) in combinations(discs, 2)]
    if min(gaps) < margin:
        raise ValueError("Leave room to cut between the discs")
    print(f"Sheet {width:g} x {height:g} cm holds the discs at least {min(gaps):.2f} cm apart")


def assemble() -> None:
    """Check every disc on the cap and the card sheet, then keep the 12 cm disc for the opening view."""
    d = dimensions()
    _check_sheet(d)
    ring_top, cap_bottom = _bottle(d)
    card = material("Brown corrugated card", (0.66, 0.47, 0.28), (3, 30, 3), 0.006)
    tape = material("Yellow tape", (1.0, 0.72, 0.08), (12, 12, 12), 0.004, 0.35)
    ink = material("Pencil slit", (0.15, 0.12, 0.1), (10, 10, 10), 0.001)
    for diameter in d["discs"]:
        parts = _fitted_disc(d, diameter, ring_top, cap_bottom, card, tape)
        if diameter != d["discs"][-1]:
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)
    for x, y, diameter in d["spares"]:
        _spare(d, x, y, diameter, card, ink)
    mat = material("Pale linen mat", (0.86, 0.83, 0.74), (18, 18, 18), 0.004)
    kitchen_table(d["mat_width"], d["mat_depth"], mat)
    light((-30, -45, 60), (0, 0, 10), 14000, 40)
    light((35, -15, 45), (0, 0, 10), 8000, 30)
