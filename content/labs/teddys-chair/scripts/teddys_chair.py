"""Build the cardboard chair and check the removable rib grid fit.

Purpose: Model a seat carried between two walls and a separate slot-together grid.
Scope: Dimensions are in centimetres. Support and slot contact are checked at the nominal
    unloaded shape. The plush toy is a scale prop. Deflection under load, tape adhesion
    and a child's ability to slide in the grid require a physical trial.
Usage: Run make model teddys-chair or make render teddys-chair from the repository root.
Outputs: Save a Blender scene of the chair with the grid and print the assembly clearances.
Failure: Raise ValueError if the grid pins up the seat, misses its supports or cannot slide into place.
Used by: The shared Blender studio and the illustrated opening for this lab.
"""

import bpy
from geometry import check_length
from studio import box, dimensions, light, material


def _soft_part(name, location, size, fabric):
    """Add an ellipsoid to the small plush toy silhouette."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=location, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(fabric)
    for face in part.data.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Check that the unloaded grid touches the seat and rests on both folded supports."""
    d = dimensions()
    span, depth, seat = d["seat_span"], d["seat_depth"], d["seat_height"]
    card_thickness, seat_thickness = d["card_thickness"], d["seat_thickness"]
    width, length, rib_height = d["cross_rib"], d["centre_rib"], d["rib_height"]
    ledge, rib_bottom = d["support_width"], d["support_height"]
    front, gap = d["slot_from_end"], d["slot_gap"]
    clearance = (span - width) / 2
    # The cross ribs must stay on both supports even when the grid is pushed against one side.
    worst = ledge - 2 * clearance
    if clearance <= 0 or worst < 0.5 or length >= depth:
        raise ValueError("The grid must slide between the sides, rest on both supports and clear the backrest")
    check_length("Upper ribs meet seat underside", rib_bottom + rib_height, seat)
    check_length("Slots sit symmetrically in the centre rib", 2 * front + gap, length)
    print(
        f"Grid overlap {ledge - clearance:.2f} cm on each support, at least {worst:.2f} cm when pushed aside. "
        f"Grid top touches seat. Clearance above base {rib_bottom:g} cm"
    )

    card = material("Reused box card", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    grid = material("Blue corrugated card", (0.05, 0.3, 0.62), (12, 24, 24), 0.007)
    middle = material("Coral corrugated card", (0.75, 0.16, 0.1), (12, 24, 24), 0.007)
    support = material("Green corrugated card", (0.08, 0.4, 0.17), (12, 24, 24), 0.007)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    fabric = material("Brown toy fabric", (0.36, 0.19, 0.08), (65, 65, 65), 0.07)
    muzzle = material("Tan toy fabric", (0.62, 0.42, 0.2), (65, 65, 65), 0.07)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)

    base = card_thickness
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    box("Base", (0, 0, base / 2), (14, 14, base), card, 0.03)
    box("Backrest", (0, (depth + base) / 2, base + 7), (14, base, 14), card, 0.03)
    box("Thin seat", (0, 0, base + seat + seat_thickness / 2), (d["seat_width"], depth, seat_thickness), card, 0.01)
    for sign in (-1, 1):
        wall_x = sign * (span + base) / 2
        box("Side", (wall_x, 0, base + seat / 2), (base, depth, seat), card, 0.03)
        box("Folded foot", (sign * (span / 2 + 0.65), 0, base * 1.5), (0.7, depth, base), card, 0.02)
        middle_x = sign * (span - ledge) / 2
        box("Support top", (middle_x, 0, base + rib_bottom - base / 2), (ledge, depth, base), support, 0.02)
        for leg in (-1, 1):
            leg_x = middle_x + leg * (ledge - base) / 2
            box(
                "Support leg",
                (leg_x, 0, base + (rib_bottom - base) / 2),
                (base, depth, rib_bottom - base),
                support,
                0.02,
            )
        for y in (-4, 4):
            top = base + seat + seat_thickness
            box("Seat tape", (sign * 6.05, y, top + 0.012), (0.95, 1.6, 0.025), tape, 0.01)
            box("Seat tape end", (sign * 6.515, y, top - 0.45), (0.025, 1.6, 0.92), tape, 0.01)

    centre = base + rib_bottom + rib_height / 2
    half = rib_height / 4
    # The centre rib touches the backrest, so the grid sits half the spare depth behind the middle.
    shift = (depth - length) / 2
    slots = (shift - gap / 2, shift + gap / 2)
    for y in slots:
        box("Cross rib below slot", (0, y, centre - half), (width, base, 2 * half), grid, 0)
        for sign in (-1, 1):
            piece = (width - base) / 2
            box("Cross rib above slot", (sign * (width + base) / 4, y, centre + half), (piece, base, 2 * half), grid, 0)
    start, end = shift - length / 2, shift + length / 2
    box("Centre rib above slots", (0, shift, centre + half), (base, length, 2 * half), middle, 0)
    edges = (start, slots[0] - base / 2, slots[0] + base / 2, slots[1] - base / 2, slots[1] + base / 2, end)
    for lo, hi in zip(edges[::2], edges[1::2], strict=True):
        box("Centre rib between slots", (0, (lo + hi) / 2, centre - half), (base, hi - lo, 2 * half), middle, 0)
    box("Measuring mark", (0, -depth / 2 + 0.5, base + seat + seat_thickness + 0.005), (0.12, 1, 0.02), middle, 0)

    toy = base + seat + seat_thickness
    _soft_part("Teddy body", (0, 0.8, toy + 2.3), (2.1, 1.7, 2.3), fabric)
    _soft_part("Teddy head", (0, 0.15, toy + 5.2), (1.9, 1.55, 1.55), fabric)
    _soft_part("Muzzle", (0, -1.2, toy + 4.95), (0.9, 0.6, 0.55), muzzle)
    _soft_part("Nose", (0, -1.72, toy + 5.12), (0.27, 0.18, 0.18), dark)
    for sign in (-1, 1):
        _soft_part("Ear", (sign * 1.35, 0.2, toy + 6.35), (0.67, 0.45, 0.67), fabric)
        _soft_part("Eye", (sign * 0.66, -1.2, toy + 5.62), (0.17, 0.13, 0.2), dark)
        _soft_part("Arm", (sign * 2.02, 0.15, toy + 2.6), (0.85, 0.9, 1.15), fabric)
        _soft_part("Foot", (sign * 1.36, -1.3, toy + 0.75), (0.85, 1.55, 0.75), fabric)
    light((-12, -16, 25), (0, 0, 5), 2400, 14)
    light((15, 15, 20), (0, 0, 5), 1100, 12)
