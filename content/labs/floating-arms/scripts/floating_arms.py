"""Model the doorway and paper reference used for the fingertip comparison.

Purpose: Check the fixed visual reference and transitions between the start
    and observation positions without imposing one body size on participants.
Scope: Dimensions are in centimetres. The layout models clear floor, an open
    frame, the paper scale on the wall beside it and two floor marks. It does not model an adult's physical response.
Usage: Run make model floating-arms or make render floating-arms at the repository root.
Outputs: Add the frame, scale and floor markers to the shared studio scene.
Failure: Raise an error if the scale overlaps the frame or a line falls off the sheet.
Used by: The Little Makers Lab Blender model check and illustrated opening.
    The actual site still needs fit and comfort checks before the demonstration.
"""

from geometry import mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the two floor marks and the height scale fit the doorway."""
    d = dimensions()
    width, thickness, height = d["opening"]
    sheet_width, sheet_height, sheet_thickness = d["sheet"]
    wall = material("Sage wall", (0.50, 0.62, 0.49), (12, 12, 12), 0.008)
    frame = material("Wooden jamb", (0.52, 0.29, 0.17), (1, 25, 16), 0.01)
    paper = material("Paper scale", (0.97, 0.96, 0.92), (14, 14, 14), 0.003)
    tape = material("Yellow floor tape", (0.91, 0.59, 0.08), (11, 11, 11), 0.002)
    ink = material("Scale marks", (0.04, 0.12, 0.18), (18, 18, 18), 0.002)
    floor = material("Oak floor", (0.61, 0.42, 0.25), (16, 1, 14), 0.015)

    for x in (-width / 2 - 150, width / 2 + 150):
        box("Wall side", (x, 0, 130), (300, thickness, 260), wall, 0.2)
    for x in (-width / 2 - 1.5, width / 2 + 1.5):
        box("Jamb", (x, 0, height / 2), (3, thickness + 1, height), frame, 0.1)
    box("Lintel", (0, 0, height + 1.5), (width + 6, thickness + 1, 3), frame, 0.1)
    box("Wall over opening", (0, 0, (height + 263) / 2), (width, thickness, 257 - height), wall, 0.2)
    # The scale hangs on the wall just beside the frame, its lower edge level with hanging fingertips.
    front = -thickness / 2
    sheet_x = width / 2 + 3 + d["sheet_gap"] + sheet_width / 2
    sheet = box(
        "Paper height scale",
        (sheet_x, front - sheet_thickness, d["zero_height"] + sheet_height / 2),
        (sheet_width, sheet_thickness, sheet_height),
        paper,
        0,
    )
    box("Tape on scale", (sheet_x, front - 2 * sheet_thickness, d["zero_height"] + sheet_height), (9, 0.06, 4), tape, 0)
    for i in range(1, d["lines"] + 1):
        z = d["zero_height"] + i * d["band_spacing"]
        box("Scale line", (sheet_x, front - 2 * sheet_thickness, z), (sheet_width - 4, 0.05, 0.35), ink, 0)
    adult_y = front - d["step"]
    observer_y = adult_y - d["viewing_distance"]
    for y in (adult_y, observer_y):
        plan_stroke("Position mark", (-17, y), (17, y), 0.01, tape, 6)
    box("Clear floor", (0, 0, -0.5), (760, 700, 1), floor, 0.25)
    room = material("Wall in adjoining room", (0.86, 0.83, 0.74), (10, 10, 10), 0.004)
    box("Back of adjoining room", (0, 115, 130), (700, thickness, 260), room, 0.2)

    sheet_left, _ = mesh_extent(sheet, 0)
    _, sheet_top = mesh_extent(sheet, 2)
    if sheet_left <= width / 2 + 3 or d["zero_height"] + d["lines"] * d["band_spacing"] >= sheet_top:
        raise ValueError("Check that the scale clears the frame and holds every line")
    print(
        f"Doorway: {width:g} cm across, {d['lines']} lines every {d['band_spacing']:g} cm, scale from {d['zero_height']:g} to {sheet_top:g} cm, "
        f"adult mark {d['step']:g} cm from the wall, viewing mark {d['viewing_distance']:g} cm further"
    )
    light((-160, -260, 250), (0, 0, 90), 130000, 160)
    light((190, -230, 230), (30, 0, 80), 90000, 140)
