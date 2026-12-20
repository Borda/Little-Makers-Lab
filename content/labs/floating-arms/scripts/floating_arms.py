"""Model the doorway and paper reference used for the wrist comparison.

Purpose: Check the fixed visual reference and transitions between the start
    and observation positions without imposing one body size on participants.
Scope: Dimensions are in centimetres. The layout models clear floor, an open
    frame and the marked grid on the cupboard front beside the forward mark. It does not model an adult's physical response.
Usage: Run make model floating-arms or make render floating-arms at the repository root.
Outputs: Add the frame, cupboard, scale and floor markers to the shared studio scene.
Failure: Raise an error if the grid does not fit, the frame is too narrow
    for the reference layout or the step does not clear the frame.
Used by: The Little Makers Lab Blender model check and illustrated opening.
    The actual site still needs fit and comfort checks before the demonstration.
"""

from geometry import mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the two floor marks and the wrist reference fit the opening."""
    d = dimensions()
    width, thickness, height = d["opening"]
    cupboard_width = d["cupboard_width"]
    cupboard_height = d["cupboard_height"]
    grid_width, grid_height, grid_thickness = d["grid"]
    grid_z = d["wrist_height"] + grid_height / 2
    step = d["step"]
    wall = material("Sage wall", (0.50, 0.62, 0.49), (12, 12, 12), 0.008)
    frame = material("Wooden jamb", (0.52, 0.29, 0.17), (1, 25, 16), 0.01)
    paper = material("Wrist scale", (0.92, 0.88, 0.71), (14, 14, 14), 0.003)
    tape = material("Yellow floor tape", (0.91, 0.59, 0.08), (11, 11, 11), 0.002)
    ink = material("Scale marks", (0.04, 0.12, 0.18), (18, 18, 18), 0.002)
    floor = material("Oak floor", (0.61, 0.42, 0.25), (16, 1, 14), 0.015)

    for x in (-width / 2 - 150, width / 2 + 150):
        box("Wall side", (x, 0, 130), (300, thickness, 260), wall, 0.2)
    for x in (-width / 2 - 1.5, width / 2 + 1.5):
        box("Jamb", (x, 0, height / 2), (3, thickness + 1, height), frame, 0.1)
    box("Lintel", (0, 0, height + 1.5), (width + 6, thickness + 1, 3), frame, 0.1)
    box("Wall over opening", (0, 0, (height + 263) / 2), (width, thickness, 257 - height), wall, 0.2)
    # The scale faces the viewer in the plane of the forward trial mark.
    front = -step
    cupboard_depth = step - thickness / 2
    grid_x = -width / 2 - 3 - cupboard_width / 2
    box(
        "Cupboard",
        (grid_x, front + cupboard_depth / 2, cupboard_height / 2),
        (cupboard_width, cupboard_depth, cupboard_height),
        frame,
        0.1,
    )
    grid = box(
        "Paper height reference",
        (grid_x, front - grid_thickness, grid_z),
        (grid_width, grid_thickness, grid_height),
        paper,
        0,
    )
    for i in range(1, round(grid_height / d["band_spacing"])):
        z = d["wrist_height"] + i * d["band_spacing"]
        box("Height band", (grid_x, front - 2 * grid_thickness, z), (grid_width - 2, 0.05, 0.18), ink, 0)
    for y in (0, -step):
        plan_stroke("Position mark", (-15, y), (15, y), 0.01, tape, 2)
    observer_y = -step - d["viewing_distance"]
    plan_stroke("Observer mark", (-10, observer_y), (10, observer_y), 0.01, tape, 2)
    box("Clear floor", (0, 0, -0.5), (700, 440, 1), floor, 0.25)
    room = material("Wall in adjoining room", (0.32, 0.38, 0.32), (10, 10, 10), 0.004)
    box("Back of adjoining room", (0, 115, 130), (700, thickness, 260), room, 0.2)

    grid_left, grid_right = mesh_extent(grid, 0)
    if (
        not grid_x - cupboard_width / 2 < grid_left < grid_right < grid_x + cupboard_width / 2
        or grid_z + grid_height / 2 > cupboard_height
        or cupboard_depth <= 1
        or observer_y >= -step
    ):
        raise ValueError("Check that the height reference and step fit the opening")
    print(
        f"Doorway: {width:g} cm across, {step:g} cm step, {d['band_spacing']:g} cm bands, scale {step:g} cm forward, viewing mark {d['viewing_distance']:g} cm ahead"
    )
    light((-90, -110, 180), (0, 0, 100), 20000, 110)
    light((90, -60, 170), (0, 0, 90), 14000, 80)
