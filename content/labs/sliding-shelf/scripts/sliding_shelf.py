"""Build the taped swing-out shelf and check three level positions.

Purpose: Model a table-top parallelogram shelf built with two matching arm strips and flexible tape hinges.
Scope: Dimensions are centimetres. The hinges use fixed ideal axes separated from each arm end by a small gap.
    The scene models board thickness, the folded shelf and the fixed carton. Hinge strength and flexibility
    require a physical trial.
Usage: Run make model sliding-shelf or make lab sliding-shelf from the repository root.
Outputs: Populate the Blender scene with the middle comparison position and report heights and clearances.
Failure: Unequal hinge spacing, inadequate clearance or a tilted deck stops generation.
Used by: The shared Blender studio and the side-view SVG generator for the comparison card.
"""

from math import atan2, cos, isclose, sin, sqrt


def pose(d: dict, pull: float) -> tuple[float, float]:
    """Return the arm angle and the lower edge height for a horizontal travel value."""
    length = d["arm_length"] + 2 * d["joint_gap"]
    if not 0 < pull < length:
        raise ValueError("The reach must lie within the rising arm arc")
    rise = sqrt(length**2 - pull**2)
    return atan2(rise, pull), d["fixed_hinges"][0] + rise - d["moving_hinges"][0]


def _parts(d, pull, finishes):
    """Fold the shelf at a right angle and tape the two horizontal-width strips in place."""
    import bpy
    from studio import box

    blue, teal, amber, tape = finishes
    angle, bottom = pose(d, pull)
    arm, width, thickness = d["arm_length"], d["arm_width"], d["board"]
    gap, back, depth = d["joint_gap"], d["shelf_back"], d["shelf_depth"]
    rise = bottom + d["moving_hinges"][0] - d["fixed_hinges"][0]
    panel = box("Shelf back", (pull + thickness / 2, 0, bottom + back / 2), (thickness, width, back), blue, 0)
    deck = box("Folded deck", (pull + depth / 2, 0, bottom + back + thickness / 2), (depth, width, thickness), blue, 0)
    arms = []
    hinges = []
    for z, finish in zip(d["fixed_hinges"], (amber, teal)):
        strip = box("Cardboard arm", (pull / 2, 0, z + rise / 2), (arm, width, thickness), finish, 0)
        strip.rotation_euler.y = -angle
        arms.append(strip)
        for side, x, height in [(1, 0, z), (-1, pull, z + rise)]:
            # The tape lies on each strip face and folds onto the opposing wall.
            for face in (-1, 1):
                surface = face * (thickness / 2 + 0.012)
                profile = [(x + side * 0.015, height + face * 0.65), (x + side * 0.015, height + face * 0.06)]
                profile.extend(
                    (
                        x + side * reach * cos(angle) - surface * sin(angle),
                        height + side * reach * sin(angle) + surface * cos(angle),
                    )
                    for reach in (gap, gap + 0.85)
                )
                vertices = [(px, y, pz) for px, pz in profile for y in (-(width - 0.3) / 2, (width - 0.3) / 2)]
                mesh = bpy.data.meshes.new("Cloth tape")
                mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, 6, 2)])
                patch = bpy.data.objects.new("Tape hinge patch", mesh)
                patch.data.materials.append(tape)
                bpy.context.collection.objects.link(patch)
                hinges.append(patch)
    return panel, deck, arms, hinges


def _check_fit(d, pull, carton, panel, deck, arms):
    """Measure finished mesh surfaces, hinge geometry and unobstructed arm ends."""
    import bpy
    from mathutils import Vector

    bpy.context.view_layer.update()
    angle, bottom = pose(d, pull)

    def vertices(part):
        """Read finished world coordinates rather than the input primitive dimensions."""
        return [part.matrix_world @ vertex.co for vertex in part.data.vertices]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    box_face = max(v.x for v in vertices(carton))
    moving_face = min(v.x for v in vertices(panel))
    check("Horizontal gap", moving_face - box_face, pull)
    check(
        "Deck underside meets the edge of the fold", min(v.z for v in vertices(deck)), max(v.z for v in vertices(panel))
    )
    front, rear = max(v.x for v in vertices(deck)), min(v.x for v in vertices(deck))
    front_height = max(v.z for v in vertices(deck) if isclose(v.x, front, abs_tol=0.00001))
    rear_height = max(v.z for v in vertices(deck) if isclose(v.x, rear, abs_tol=0.00001))
    check("Both deck edges level", front_height, rear_height)
    check("Deck height", front_height, bottom + d["shelf_back"] + d["board"])

    limit = float("inf")
    for strip, fixed, moving in zip(arms, d["fixed_hinges"], d["moving_hinges"]):
        half = d["arm_length"] / 2
        ends = [strip.matrix_world @ Vector((x, 0, 0)) for x in (-half, half)]
        touch = d["joint_gap"]
        for end, pivot_x, pivot_z, sign in [(ends[0], box_face, fixed, 1), (ends[1], moving_face, bottom + moving, -1)]:
            check("Hinge gap across", end.x - pivot_x, sign * touch * cos(angle))
            check("Hinge gap up", end.z - pivot_z, sign * touch * sin(angle))
        limit = min(
            limit, min(v.x for v in vertices(strip)) - box_face, moving_face - max(v.x for v in vertices(strip))
        )
        if min(v.z for v in vertices(strip)) <= 0 or max(abs(v.y) for v in vertices(strip)) > d["box_width"] / 2:
            raise ValueError("The arm must clear the table and fit across the box face")
    spacing = d["fixed_hinges"][1] - d["fixed_hinges"][0]
    if limit <= 0 or spacing * cos(angle) <= d["board"]:
        raise ValueError("Both arm strips must clear the walls and each other")
    print(f"Pull {pull:g} cm: front and rear {front_height:.2f} cm, each arm clears the walls by {limit:.3f} cm")


def assemble() -> None:
    """Check all three fitted positions and leave one complete shelf for the opening."""
    import bpy
    from studio import box, dimensions, light, material

    d = dimensions()
    fixed, moving = d["fixed_hinges"], d["moving_hinges"]
    if not 0 < fixed[0] < fixed[1] < d["box_height"] or not 0 < moving[0] < moving[1] < d["shelf_back"]:
        raise ValueError("All hinges must lie within their mounting faces")
    if not isclose(fixed[1] - fixed[0], moving[1] - moving[0]):
        raise ValueError("Both faces must mark the same gap between the two hinge axes")
    grain = (15, 16, 31)
    kraft = material("Brown shipping carton", (0.60, 0.35, 0.17), grain, 0.018)
    edge = material("Dark folding seam", (0.22, 0.11, 0.058), grain, 0.010)
    blue = material("Blue shelf card", (0.035, 0.32, 0.61), grain, 0.013)
    teal = material("Green arm card", (0.13, 0.44, 0.25), grain, 0.013)
    amber = material("Orange arm card", (0.92, 0.34, 0.07), grain, 0.013)
    tape = material("Warm cloth tape", (0.81, 0.69, 0.33), (28, 29, 10), 0.009)
    depth, width, height = d["box_depth"], d["box_width"], d["box_height"]
    carton = box("Closed sturdy box", (-depth / 2, 0, height / 2), (depth, width, height), kraft, 0.09)
    box("Carton closure seam", (-depth / 2, 0, height + 0.005), (depth - 0.25, 0.08, 0.01), edge, 0)
    box("Carton closure tape", (-depth / 2, 0, height + 0.02), (4.5, 2.5, 0.025), tape, 0.02)
    for y in (-width / 2, width / 2):
        box("Tape carton to tabletop", (-depth / 2, y, 0.06), (6, 1.4, 0.12), tape, 0.02)

    near, middle, far = d["positions"]
    if not near < middle < far:
        raise ValueError("The three test positions must open progressively")
    for pull in (near, far, middle):
        panel, deck, arms, hinges = _parts(d, pull, (blue, teal, amber, tape))
        _check_fit(d, pull, carton, panel, deck, arms)
        if pull != middle:
            for part in (panel, deck, *arms, *hinges):
                bpy.data.objects.remove(part, do_unlink=True)

    tabletop = material("Indigo work table", (0.16, 0.23, 0.30), (11, 11, 11), 0.008)
    box("Table", (0, 0, -1), (170, 170, 2), tabletop, 0.3)
    light((2, -17, 26), (0, 0, 9), 12000, 25)
    light((19, 9, 25), (0, 0, 9), 5600, 17)
