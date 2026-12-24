"""Model a directly driven hand torch and its paper target at rest.

Purpose: Show the fixed positions used to compare a patch of light at different hand-crank rates.
Scope: Dimensions are nominal centimetres for the depicted torch and folded towel. The model checks the crank envelope,
    rest contact and torch-to-target spacing. It does not model or certify any borrowed torch or predict output.
Usage: Run make model hand-cranked-dynamo or make render hand-cranked-dynamo from the repository root.
Outputs: Populate the Blender scene and report representative sweep clearances and target alignment.
Failure: Raise ValueError if the representative crank intersects the table or its rest, or the target is misaligned.
Used by: Standalone, chapter and book publication rendering via tools/studio.py.
"""

from geometry import beveled_cylinder, check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place an enclosed representative torch and its target and check the crank envelope."""
    d = dimensions()
    length, height, width = d["body_length"], d["body_height"], d["body_width"]
    stand_z, stand_width = d["stand_height"], d["stand_width"]
    radius, knob_radius = d["crank_radius"], d["knob_radius"]
    face = -9.0
    rear = face - length
    centre_x = (face + rear) / 2
    axis_z = stand_z + height / 2

    red = material("Red case", (0.63, 0.063, 0.043), (11, 12, 14), 0.002, 0.28)
    dark = material("Dark plastic", (0.023, 0.04, 0.055), (10, 11, 11), 0.005, 0.31)
    lens = material("Unlit lens", (0.70, 0.79, 0.83), (11, 12, 14), 0.002, 0.18)
    cloth = material("Green towel", (0.22, 0.44, 0.34), (11, 13, 14), 0.02, 0.67)
    edge = material("Fold shadow", (0.16, 0.34, 0.27), (10, 11, 12), 0.01)
    oak = material("Ochre wood", (0.44, 0.31, 0.21), (10, 14, 11), 0.018)
    wall_finish = material("Pale blue wall", (0.41, 0.54, 0.63), (15, 15, 15), 0.004)
    pale = material("Matte white paper", (0.94, 0.94, 0.90), (13, 15, 15), 0.003)
    tape = material("Yellow masking tape", (0.87, 0.66, 0.16), (11, 11, 12), 0.003)

    stand_length = d["stand_length"]
    cloth_height = stand_z / 3
    for level in range(3):
        box(
            "Towel fold",
            (centre_x, 0, (level + 0.5) * cloth_height),
            (stand_length, stand_width, cloth_height),
            cloth if level != 1 else edge,
            0.35,
        )
    for side in (-1, 1):
        box("Stand locator tape", (centre_x, side * (stand_width / 2 + 0.6), 0.018), (5, 0.8, 0.036), tape, 0)
    body = box("Torch body", (centre_x, 0, axis_z), (length, width, height), red, 0.45)
    optic = beveled_cylinder("Unlit torch lens", (face, 0, axis_z), 1.5, 0.35, lens, horizontal=True)
    beveled_cylinder("Lens rim", (face - 0.23, 0, axis_z), 1.72, 0.18, dark, horizontal=True)
    beveled_cylinder("Crank shaft", (rear - 0.45, 0, axis_z), 0.45, 0.9, dark, horizontal=True)
    arm = box("Crank arm", (rear - 1, 0, axis_z + radius / 2), (0.52, 0.83, radius + 0.6), dark, 0.18)
    beveled_cylinder("Crank grip", (rear - 1.9, 0, axis_z + radius), knob_radius, 1.45, dark, horizontal=True)
    stand_rear = centre_x - stand_length / 2
    if mesh_extent(arm, 0)[1] >= stand_rear or axis_z - radius - knob_radius <= 0:
        raise ValueError("The crank envelope must clear the towel and tabletop")
    check_length("Torch sits on the towel", mesh_extent(body, 2)[0], stand_z)

    target_x = mesh_extent(optic, 0)[1] + d["target_distance"]
    side = d["target_side"]
    table_left, wall_face = -48, target_x + 0.04
    box("Table", ((table_left + wall_face) / 2, 0, -0.6), (wall_face - table_left, 65, 1.2), oak, 0.15)
    paper = box("Paper target", (target_x + 0.02, 0, axis_z), (0.04, side, side), pale, 0)
    box("Wall behind the target", (wall_face + 0.41, 0, 9), (0.82, 65, 22), wall_finish, 0)
    for edge_sign in (-1, 1):
        box(
            "Target mounting tape",
            (target_x - 0.014, edge_sign * (side / 2 - 1.1), axis_z + side / 2 - 0.2),
            (0.028, 0.8, 2.3),
            tape,
            0,
        )
    check_length("Lens to paper", mesh_extent(paper, 0)[0] - mesh_extent(optic, 0)[1], d["target_distance"])
    check_length("Paper centre at lens height", sum(mesh_extent(paper, 2)) / 2, axis_z)
    print(
        f"Checked {d['target_distance']:g} cm target distance and {axis_z - radius - knob_radius:g} cm crank clearance over the table"
    )
    light((-20, -23, 25), (0, 0, 3), 7600, 21)
    light((10, 14, 22), (0, 0, 3), 3400, 20)
