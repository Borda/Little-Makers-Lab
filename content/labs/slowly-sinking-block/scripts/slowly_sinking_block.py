"""Assemble two marked blocks on modelling clay, one of them under a bridge of two books.

Purpose: Let maintainers inspect the matching pads and blocks and the level book bridge at the start of the test.
Scope: Resolve both pads, both blocks, two large books and the low pile from dimensions in centimetres.
Usage: Run make model slowly-sinking-block to check contacts, clearances and the share of the load on the block.
Outputs: Provide the shared studio with a tabletop opening and report the starting mark height and the load share.
Failure: Raise an error if the bridge is not level, the free block is not clear of it or the block carries too little.
Used by: Standalone lab proofing and opening artwork. The setup cannot predict how far a particular clay will creep.
"""

from geometry import check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that both blocks start alike and that the books bridge the loaded block and the pile."""
    d = dimensions()
    pad_x, pad_y, pad_z = d["pad"]
    side, mark = d["cube"], d["mark"]
    book_x, book_y, book_z = d["book"]
    pile_x, pile_y, pile_z = d["pile"]
    paper_x, paper_y = d["paper"]
    if min(pad_x, pad_y) <= side or not 0 < mark < side:
        raise ValueError("Each block must fit on its pad and carry its mark on the front")
    clay = material("Blue modelling clay", (0.18, 0.51, 0.58), (19, 17, 15), 0.019)
    wood = material("Wooden block", (0.71, 0.49, 0.27), (10, 14, 99), 0.011)
    ink = material("Black marks", (0.04, 0.06, 0.06), (40, 40, 40), 0.002)
    pages = material("White paper pages", (0.9, 0.87, 0.78), (15, 15, 15), 0.003)
    sheet = material("White paper sheet", (0.93, 0.93, 0.9), (15, 15, 15), 0.002)
    covers = [
        material(f"{name} cardboard cover", color, (25, 25, 25), 0.003)
        for name, color in (
            ("Red", (0.66, 0.2, 0.15)),
            ("Blue", (0.17, 0.36, 0.62)),
            ("Yellow", (0.88, 0.62, 0.17)),
            ("Green", (0.25, 0.5, 0.3)),
        )
    ]
    table = material("Pale tabletop", (0.62, 0.68, 0.7), (14, 14, 10), 0.004)

    def book(center: tuple, size: tuple, cover) -> tuple:
        x, y, bottom = center
        width, depth, height = size
        board = 0.25
        low = box("Book cover", (x, y, bottom + board / 2), (width, depth, board), cover, 0.03)
        box("Book pages", (x, y, bottom + height / 2), (width - 0.5, depth - 0.5, height - 2 * board), pages, 0)
        top = box("Book cover", (x, y, bottom + height - board / 2), (width, depth, board), cover, 0.03)
        return low, top

    loaded_x = d["spacing"] / 2
    cubes = []
    for x in (-loaded_x, loaded_x):
        pad = box("Clay pad", (x, 0, pad_z / 2), (pad_x, pad_y, pad_z), clay, 0.15)
        cube = box("Cube", (x, 0, pad_z + side / 2), (side, side, side), wood, 0.03)
        box("Height mark", (x, -side / 2 - 0.01, pad_z + mark), (side - 0.1, 0.02, 0.12), ink, 0)
        check_length("Cube-to-pad contact", mesh_extent(cube, 2)[0], mesh_extent(pad, 2)[1])
        cubes.append(cube)
    front = -d["book_front"]
    pile_front = front + book_y - d["overlap"]
    for level, cover in enumerate(covers[2:]):
        _, pile_top = book((loaded_x, pile_front + pile_y / 2, level * pile_z), (pile_x, pile_y, pile_z), cover)
    bottom = pad_z + side
    check_length("Level bridge", mesh_extent(pile_top, 2)[1], bottom)
    for level, cover in enumerate(covers[:2]):
        low, _ = book((loaded_x, front + book_y / 2, bottom + level * book_z), (book_x, book_y, book_z), cover)
        if level == 0:
            check_length("Books contact block B", mesh_extent(low, 2)[0], mesh_extent(cubes[1], 2)[1])
            clearance = mesh_extent(low, 0)[0] - mesh_extent(cubes[0], 0)[1]
    share = 1 - (front + book_y / 2) / pile_front
    if clearance < 1 or share < 0.4:
        raise ValueError("Block A must stand clear of the books and block B must carry at least two fifths of them")
    print(
        f"Cube side {side:g} cm, pad height {pad_z:g} cm, initial mark {pad_z + mark:g} cm, bridge height {bottom:g} cm, "
        f"books to block A {clearance:g} cm, load share on block B {share:.0%}"
    )
    box("Paper sheet", (0, paper_y / 2 - 4, -0.01), (paper_x, paper_y, 0.02), sheet, 0)
    box("Table", (0, 0, -0.52), (160, 120, 1), table, 0)
    light((-12, -16, 25), (0, 0, 0), 10200, 13)
    light((17, 11, 30), (0, 0, 0), 5900, 13)
