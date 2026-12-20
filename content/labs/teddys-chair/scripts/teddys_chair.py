"""Build the cardboard chair and check the removable rib grid fit.

Purpose: Model a seat carried between two walls and a separate slot-together grid.
Scope: Dimensions are in centimetres. Rail and slot contact are checked at the nominal
    unloaded shape. The plush toy is a scale prop. Deflection under load, tape adhesion
    and a child's ability to slide in the grid require a physical trial.
Usage: Run make model teddys-chair or make render teddys-chair from the repository root.
Outputs: Save a Blender scene of the chair with the grid and print the assembly clearances.
Failure: Raise ValueError if the grid pins up the seat, misses its rails or cannot slide into place.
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
    """Check that the unloaded grid touches the seat and bears on two sidewall rails."""
    d = dimensions()
    span, depth, seat = d["seat_span"], d["seat_depth"], d["seat_height"]
    card_thickness, seat_thickness = d["card_thickness"], d["seat_thickness"]
    width, length, rib_height = d["rib_width"], d["rib_length"], d["rib_height"]
    rail, rib_bottom = d["rail"], seat - d["rib_height"]
    clearance = (span - width) / 2
    if not 0 < clearance < rail or not 0 < rib_bottom < seat or length >= depth:
        raise ValueError("The grid must slide over both rails and clear the base and rear wall")
    check_length("Upper ribs meet seat underside", rib_bottom + rib_height, seat)
    check_length("Rail at marked height", rib_bottom, 3)
    print(
        f"Grid rail overlap {rail - clearance:.2f} cm each side. Grid top touches seat. Clearance above base {rib_bottom:g} cm"
    )

    card = material("Reused box card", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    grid = material("Blue corrugated card", (0.01, 0.22, 0.32), (12, 24, 24), 0.007)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    fabric = material("Brown toy fabric", (0.36, 0.19, 0.08), (65, 65, 65), 0.07)
    muzzle = material("Tan toy fabric", (0.62, 0.42, 0.2), (65, 65, 65), 0.07)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)

    base = card_thickness
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    box("Base", (0, 0, base / 2), (12, 12, base), card, 0.03)
    box("Backrest", (0, depth / 2 + base / 2, base + 6), (12, base, 12), card, 0.03)
    box("Thin seat", (0, 0, base + seat + seat_thickness / 2), (12, depth, seat_thickness), card, 0.02)
    for sign in (-1, 1):
        wall_x = sign * (span + base) / 2
        box("Side", (wall_x, 0, base + seat / 2), (base, depth, seat), card, 0.03)
        box("Folded foot tab", (sign * (span / 2 + 0.5), 0, base + base / 2), (1, depth, base), card, 0.02)
        rail_x = sign * (span - rail) / 2
        box("Rail ledge", (rail_x, 0, base + rib_bottom - base / 2), (rail, depth, base), card, 0.02)
        box("Rail flap", (sign * (span - base) / 2, 0, base + rib_bottom - 0.5), (base, depth, 1), card, 0.02)
        for y in (-3.5, 3.5):
            box("Seat tape", (wall_x, y, base + seat + seat_thickness), (1.35, 0.7, 0.025), tape, 0.012)

    centre = base + rib_bottom + rib_height / 2
    for y in (-2, 2):
        box("Cross rib below slot", (0, y, centre - 0.5), (width, base, 1), grid, 0)
        for sign in (-1, 1):
            box(
                "Cross rib above slot",
                (sign * (width + base) / 4, y, centre + 0.5),
                ((width - base) / 2, base, 1),
                grid,
                0,
            )
    box("Centre rib above slots", (0, 0, centre + 0.5), (base, length, 1), grid, 0)
    for lo, hi in ((-length / 2, -2 - base / 2), (-2 + base / 2, 2 - base / 2), (2 + base / 2, length / 2)):
        box("Centre rib between slots", (0, (lo + hi) / 2, centre - 0.5), (base, hi - lo, 1), grid, 0)
    box(
        "Measuring mark",
        (0, -depth / 2 - 0.01, base + seat + seat_thickness / 2),
        (0.12, 0.02, seat_thickness),
        grid,
        0,
    )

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
