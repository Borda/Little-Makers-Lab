"""Seat three soft toys behind empty plates with eight block cakes in front.

Purpose: Show the start of the test and check that the shares fit on the plates.
Scope: Dimensions are in centimetres. The toys are scale props and the blocks are plain cubes.
Usage: Run make model teddy-picnic-shares or make render teddy-picnic-shares from the repository root.
Outputs: Add the toys, plates, blocks and a picnic cloth on floorboards to the shared studio.
Failure: Raise ValueError if parts overlap, a share does not fit its plate or every deal leaves the same number.
Used by: The shared Blender studio and the illustrated opening of this lab.
"""

from math import cos, pi, sin, sqrt

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _soft_part(name: str, location: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one ellipsoid of a plush toy."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=location, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _toy(x: float, y: float, finishes: tuple) -> None:
    """Seat a plush bear, 16 cm tall and 12 cm wide, facing the pile."""
    fur, pale, dark = finishes
    _soft_part("Teddy body", (x, y, 4.6), (4.4, 3.6, 4.6), fur)
    _soft_part("Tummy", (x, y - 2.4, 4.6), (2.7, 1.6, 3), pale)
    _soft_part("Teddy head", (x, y - 0.6, 11.4), (4, 3.4, 3.4), fur)
    _soft_part("Muzzle", (x, y - 3.6, 10.8), (1.9, 1.3, 1.2), pale)
    _soft_part("Nose", (x, y - 4.8, 11.3), (0.6, 0.4, 0.4), dark)
    for side in (-1, 1):
        _soft_part("Ear", (x + side * 2.9, y - 0.4, 14.5), (1.5, 1, 1.5), fur)
        _soft_part("Eye", (x + side * 1.45, y - 3.6, 12.5), (0.36, 0.3, 0.42), dark)
        _soft_part("Arm", (x + side * 4.4, y - 0.8, 5.4), (1.6, 1.8, 2.5), fur)
        _soft_part("Foot", (x + side * 2.7, y - 4.2, 1.6), (1.7, 2.6, 1.6), fur)


def _plate(x: float, y: float, d: dict, finish: bpy.types.Material) -> None:
    """Revolve a shallow plate with a flat well."""
    rim, well, height = d["plate"] / 2, d["plate_well"] / 2, d["plate_height"]
    profile = [(0, 0), (well, 0), (rim, height - 0.3), (rim, height), (well, 0.4), (0, 0.4)]
    n = 64
    points = [(x + r * cos(2 * pi * j / n), y + r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new("Plate")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    plate = bpy.data.objects.new("Plate", mesh)
    bpy.context.collection.objects.link(plate)
    mesh.materials.append(finish)


def _deal(blocks: int, guests: int) -> tuple[list[int], int]:
    """Give one block to every guest while the pile lasts for a full round."""
    shares = [0] * guests
    while blocks >= guests:
        shares = [share + 1 for share in shares]
        blocks -= guests
    return shares, blocks


def assemble() -> None:
    """Check the deals, the fit of the largest share and the clearances, then set the picnic."""
    d = dimensions()
    block, spacing = d["block"], d["spacing"]
    if block < 4.5:
        raise ValueError("A block must be too large for a child's mouth")
    deals = [_deal(d["blocks"], guests) for guests in d["guests"]]
    if len({left for _, left in deals}) < 2:
        raise ValueError("The compared numbers of guests must change the number of blocks left")
    largest = max(max(shares) for shares, _ in deals)
    if largest > 4 or 2 * block * sqrt(2) > d["plate_well"]:
        raise ValueError("The largest share must stand in the well of one plate")
    if spacing <= max(d["plate"], d["toy_width"]):
        raise ValueError("Neighbouring plates or toys overlap")
    # The feet reach 6.8 cm in front of the middle of a toy.
    if d["toy_y"] - 6.8 <= d["plate_y"] + d["plate"] / 2:
        raise ValueError("The feet of a toy overlap its plate")
    step = 1.6 * block
    if d["pile_y"] + step / 2 + block / 2 >= d["plate_y"] - d["plate"] / 2:
        raise ValueError("The pile touches a plate")

    floorboards(-0.2)
    cloth = material("Cream cotton cloth", (0.93, 0.86, 0.68), (16, 16, 16), 0.01)
    stripe = material("Gold cotton stripe", (0.88, 0.6, 0.2), (16, 16, 16), 0.01)
    box("Picnic cloth", (0, -13, -0.11), (88, 64, 0.2), cloth, 0.05)
    for y in (-42, 16):
        box("Cloth stripe", (0, y, -0.02), (88, 1.6, 0.05), stripe, 0)
    for x in (-41, 41):
        box("Cloth stripe", (x, -13, -0.018), (1.6, 64, 0.05), stripe, 0)
    finishes = (
        material("Brown toy fabric", (0.42, 0.2, 0.08), (30, 30, 30), 0.05),
        material("Tan toy fabric", (0.78, 0.6, 0.38), (30, 30, 30), 0.05),
        material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008),
    )
    white = material("White plate plastic", (0.86, 0.9, 0.92), (5, 5, 5), 0.003)
    for place in (-1, 0, 1):
        _toy(place * spacing, d["toy_y"], finishes)
        _plate(place * spacing, d["plate_y"], d, white)
    red = material("Red painted wood", (0.82, 0.16, 0.1), (6, 6, 6), 0.004)
    columns = d["blocks"] // 2
    for k in range(d["blocks"]):
        # The back row stands in the gaps of the front row, so all blocks can be counted.
        x = (k % columns - (columns - 1) / 2 + (k // columns - 0.5) / 2) * step
        y = d["pile_y"] + (k // columns - 0.5) * step
        box("Block cake", (x, y, block / 2), (block, block, block), red, 0.3)
    light((-30, -45, 70), (0, -10, 0), 52000, 40)
    light((40, 20, 60), (0, -10, 0), 20000, 30)
    for guests, (shares, left) in zip(d["guests"], deals, strict=True):
        print(f"{guests} guests get {shares[0]} blocks each, {left} left over")
