"""Check how the feet of the small cardboard stool meet its model floor.

Purpose: Measure the seat, cubes and bump and distinguish a three-point contact plane from a rocking square.
Scope: Dimensions are in centimetres. The analysis treats the middle of each foot as a point and compares
    support heights. The scene uses real cube meshes and rotates them to touch the raised and lower surfaces.
    Card compression, tape stretch, hand force and slipping are outside this geometry check.
Usage: Run make model uneven-stool or make render uneven-stool from the repository root.
Outputs: Create the assembled four-legged stool on the raised floor in Blender and print contact measurements.
Failure: Raise ValueError when the model would place a block outside its seat or the trials lack distinct contacts.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import asin, isclose

from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all floor layouts and show one resting pose on the raised floor."""
    d = dimensions()
    seat, floor, card = d["seat_side"], d["floor_side"], d["card_thickness"]
    foot, offset, shim = d["foot_side"], d["corner_offset"], d["shim_side"]
    rise = d["shim_layers"] * card
    if not 0 < foot < shim < 2 * offset or offset + foot / 2 >= seat / 2 or seat >= floor:
        raise ValueError("The feet and bump need room within the seat and floor")
    if not 0 < rise < foot:
        raise ValueError("The bump must remain below the stool seat")

    # The fourth contact has twice the bump height difference across the high diagonal's midpoint.
    rear_left = Vector((-offset, offset, rise))
    rear_right = Vector((offset, offset, 0))
    front_right = Vector((offset, -offset, 0))
    front_middle = Vector((0, -offset, 0))
    front_left = Vector((-offset, -offset, 0))
    high_midpoint = (rear_left + front_right) / 2
    low_midpoint = (rear_right + front_left) / 2
    normal = (rear_right - rear_left).cross(front_middle - rear_left)
    if isclose(normal.z, 0) or high_midpoint.z <= low_midpoint.z:
        raise ValueError("The tripod needs three non-collinear feet and the square needs a high diagonal")
    # At both marked press points, the line of force remains within the tripod.
    for x, y in ((-0.7, -0.7), (0.7, 0.7)):
        if not -offset < y < offset or abs(x) >= (y + offset) / 2:
            raise ValueError("Press points must stay inside the tripod")
    print(f"Flat: 4 level feet. Bump: {rise:g} cm; opposing midpoints differ by {high_midpoint.z:g} cm.")
    print(f"Tripod: all 3 feet define a plane; contact triangle area {abs(normal.z) / 2:g} cm².")

    board = material("Blue cardboard seat", (0.035, 0.32, 0.52), (20, 20, 12), 0.009)
    kraft = material("Corrugated kraft", (0.53, 0.33, 0.19), (17, 16, 11), 0.012)
    wood = material("Gold painted cubes", (0.88, 0.47, 0.042), (13, 11, 6), 0.009)
    ink = material("Press marks", (0.055, 0.13, 0.17), (8, 8, 8), 0.002)
    desk = material("Matte blue-grey worktop", (0.30, 0.40, 0.46), (0.5, 15, 13), 0.004)
    base = box("Cardboard floor", (0, 0, card / 2), (floor, floor, card), kraft, 0.012)
    for layer in range(d["shim_layers"]):
        z = card * (1.5 + layer)
        box("Cardboard bump layer", (-offset, offset, z), (shim, shim, card), kraft, 0.012)

    # In this resting pose, the two feet on the right touch the floor. The rear left sits on the bump.
    angle = asin(rise / (2 * offset))
    rotation = Matrix.Rotation(angle, 3, "Y")
    lowest_corner = rotation @ Vector((offset + foot / 2, 0, 0))
    translation = Vector((0, 0, max(v[2] for v in base.bound_box) + base.location.z - lowest_corner.z))

    def place(name, center, size, finish):
        """Apply the seat's common tilt to a block or card part."""
        part = box(name, rotation @ Vector(center) + translation, size, finish, 0.008)
        part.rotation_euler = rotation.to_euler()
        return part

    top = place("Stiff square seat", (0, 0, foot + card / 2), (seat, seat, card), board)
    if not isclose(top.dimensions.y, seat, abs_tol=0.00001):
        raise ValueError("The seat does not match the specified width")
    for x, y in ((-offset, offset), (offset, offset), (offset, -offset), (-offset, -offset)):
        leg = place("Equal cube leg", (x, y, foot / 2), (foot, foot, foot), wood)
        underside = min((leg.rotation_euler.to_matrix() @ Vector(v) + leg.location).z for v in leg.bound_box)
        expected = card + (rise if x < 0 else 0)
        if not isclose(underside, expected, abs_tol=0.00001):
            raise ValueError(f"Cube at {x, y} has underside {underside:g} cm, expected {expected:g} cm")
    for mark in (-0.7, 0.7):
        place("Dot to press", (mark, mark, foot + card + 0.015), (0.22, 0.22, 0.03), ink)
    box("Indoor worktable", (0, 0, -1), (80, 80, 2), desk, 0)
    light((-12, -9, 17), (0, 0, 1), 4200, 13)
    light((10, 4, 12), (0, 0, 1), 1250, 11)
