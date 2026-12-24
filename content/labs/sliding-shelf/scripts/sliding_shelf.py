"""Build the folded swing-out shelf and check it on no, one and two books.

Purpose: Model a shelf held upright by two equal arms with folded tabs while its foot stands on books.
Scope: Centimetres from out/geometry.json. Each fold is an ideal hinge on the wall face. The scene holds the
    box, the books, the glued shelf, both arms and a small peg figure. Card stiffness, tape and the resistance
    of the folds require a physical trial.
Usage: Run make model sliding-shelf or make lab sliding-shelf from the repository root.
Outputs: Fill the Blender scene with the shelf on two books and report heights, clearances and the tilt of the
    changed build for the oldest group.
Failure: A tilted deck, an arm that touches the books or a foot off its support stops the build.
Used by: The shared Blender studio. The editable drawings use the same measurements.
"""

from math import asin, atan2, cos, degrees, hypot, isclose, sin, sqrt


def pose(d: dict, base: float) -> tuple[float, float]:
    """Return the reach and the rise of both arms for a foot standing at the given height."""
    rise = base + d["shelf_folds"][0] - d["box_folds"][0]
    if abs(rise) >= d["arm_length"]:
        raise ValueError("The arms cannot reach this height")
    return sqrt(d["arm_length"] ** 2 - rise**2), rise


def tilt(d: dict, base: float) -> float:
    """Return the lean of the shelf back in degrees after the upper box tab moves down.

    Positive tips forward.
    """
    low, high = d["shelf_folds"]
    lower, upper = d["box_folds"][0], d["box_folds"][1] - d["lowered"]

    def slack(lean):
        """Compare the upper arm with the gap it must bridge while the lower arm stays tight."""
        height = base + low * cos(lean)
        reach = sqrt(d["arm_length"] ** 2 - (height - lower) ** 2)
        x = reach + (high - low) * sin(lean)
        return hypot(x, base + high * cos(lean) - upper) - d["arm_length"]

    left, right = -0.6, 0.6
    for _ in range(60):
        middle = (left + right) / 2
        left, right = (middle, right) if slack(middle) < 0 else (left, middle)
    return degrees(left)


def _shelf(d, base, reach, finish):
    """Fold one strip into a back, a deck, a brace and a flap."""
    from studio import box

    card, width, back, depth = d["card"], d["strip_width"], d["shelf_back"], d["shelf_depth"]
    top = base + back
    panel = box("Shelf back", (reach + card / 2, 0, base + back / 2), (card, width, back), finish, 0)
    deck = box("Deck", (reach + depth / 2, 0, top + card / 2), (depth, width, card), finish, 0)
    drop = sqrt(d["brace"] ** 2 - depth**2)
    brace = box("Brace", (reach + depth / 2, 0, top - drop / 2), (d["brace"], width, card), finish, 0)
    brace.rotation_euler.y = -asin(drop / d["brace"])
    flap = box("Flap", (reach + 1.5 * card, 0, top - d["flap"] / 2), (card, width, d["flap"]), finish, 0)
    if not isclose(drop, d["flap"]):
        raise ValueError("The flap must fill the back between the brace and the deck")
    return [panel, deck, brace, flap]


def _arms(d, base, reach, rise, finishes, tape):
    """Hang both strips between the wall and the shelf with every tab pointing down."""
    from studio import box

    card, width, tab = d["card"], d["strip_width"], d["tab"]
    arms, extras = [], []
    for wall, shelf, finish in zip(d["box_folds"], d["shelf_folds"], finishes, strict=True):
        arm = box("Arm", (reach / 2, 0, wall + rise / 2), (d["arm_length"], width, card), finish, 0)
        arm.rotation_euler.y = -atan2(rise, reach)
        arms.append(arm)
        for x, z, side in ((0, wall, 1), (reach, base + shelf, -1)):
            extras.append(box("Tab", (x + side * card / 2, 0, z - tab / 2), (card, width, tab), finish, 0))
            strip = (0.02, width + 2, 1.2) if side > 0 else (0.02, width, 1.2)
            extras.append(box("Tape", (x + side * (card + 0.015), 0, z - 1.3), strip, tape, 0))
    return arms, extras


def _books(d, count):
    """Stack equal books behind the line on the table."""
    from studio import box, material

    depth, breadth, thick = d["book"]
    pages = material("Paper edges", (0.95, 0.84, 0.62), (0.3, 0.3, 26), 0.03)
    parts = []
    for i, colour in enumerate([(0.008, 0.32, 0.28), (0.3, 0.05, 0.09)][:count]):
        cloth = material("Cloth binding", colour, (15, 15, 15), 0.02)
        x, z = d["book_line"] + depth / 2, (i + 0.5) * thick
        parts.append(box("Pages", (x, 0, z), (depth - 0.4, breadth - 0.4, thick - 0.36), pages, 0.04))
        for sign in (-1, 1):
            cover = (x, 0, z + sign * (thick / 2 - 0.09))
            parts.append(box("Cover", cover, (depth, breadth, 0.18), cloth, 0))
    return parts


def _figure(x, z):
    """Stand a small wooden peg figure on the deck."""
    import bpy
    from geometry import smooth_cylinder
    from studio import material

    coat = material("Red painted wood", (0.72, 0.07, 0.03), (10, 10, 3), 0.004)
    wood = material("Beech wood", (0.86, 0.6, 0.36), (10, 10, 3), 0.004)
    body = smooth_cylinder("Figure body", (x, 0, z + 1.1), 0.85, 2.2, coat, sides=48)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.8, location=(x, 0, z + 2.75))
    head = bpy.context.object
    head.name = "Figure head"
    head.data.materials.append(wood)
    bpy.ops.object.shade_smooth()
    return [body, head]


def _check_fit(d, base, reach, shelf, arms, books):
    """Measure the finished meshes in world coordinates."""
    import bpy

    bpy.context.view_layer.update()

    def vertices(part):
        """Read the placed corners of one part."""
        return [part.matrix_world @ vertex.co for vertex in part.data.vertices]

    def check(label, actual, expected):
        """Allow for Blender's single precision in centimetres."""
        if not isclose(actual, expected, abs_tol=0.0001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    panel, deck = shelf[:2]
    support = max((v.z for part in books for v in vertices(part)), default=0)
    check("Foot on its support", min(v.z for v in vertices(panel)), support)
    corners = vertices(deck)
    heights = [
        max(v.z for v in corners if isclose(v.x, edge(c.x for c in corners), abs_tol=0.0001)) for edge in (min, max)
    ]
    check("Front edge as high as the back edge", heights[1], heights[0])
    check("Deck above the support", heights[1] - support, d["shelf_back"] + d["card"])
    if books and reach < d["book_line"] + 0.4:
        raise ValueError("The foot must stand on the books")
    slope = (base + d["shelf_folds"][0] - d["box_folds"][0]) / reach
    room = min(d["box_folds"][0] + slope * x for x in (d["book_line"], reach)) - d["card"] - support
    if room <= 0 or min(v.z for v in vertices(arms[0])) <= 0:
        raise ValueError("The lower arm must clear the books and the table")
    if max(abs(v.y) for arm in arms for v in vertices(arm)) > d["box_width"] / 2:
        raise ValueError("The arms must fit across the box face")
    print(
        f"Foot at {support:g} cm: reach {reach:.2f} cm, both edges {heights[1]:.2f} cm above the table, "
        f"lower arm {room:.2f} cm above the books, upper box tab {d['lowered']} cm lower leans {tilt(d, base):+.1f}°"
    )
    return heights[1]


def assemble() -> None:
    """Check all three floors and keep the shelf on two books for the opening."""
    import bpy
    from studio import box, dimensions, light, material

    d = dimensions()
    if not isclose(d["box_folds"][1] - d["box_folds"][0], d["shelf_folds"][1] - d["shelf_folds"][0]):
        raise ValueError("Both walls must hold the folds the same distance apart")
    if d["shelf_folds"][0] < d["tab"] or d["box_folds"][1] >= d["box_height"]:
        raise ValueError("Every tab must lie on its wall")
    grain = (15, 16, 31)
    kraft = material("Brown shipping carton", (0.60, 0.35, 0.17), grain, 0.018)
    seam = material("Dark carton seam", (0.22, 0.11, 0.058), grain, 0.010)
    blue = material("Blue cardstock", (0.09, 0.42, 0.72), grain, 0.006)
    green = material("Green cardstock", (0.12, 0.47, 0.28), grain, 0.006)
    orange = material("Orange cardstock", (0.92, 0.38, 0.09), grain, 0.006)
    tape = material("Yellow tape", (0.86, 0.62, 0.16), (28, 29, 10), 0.004)
    depth, width, height = d["box_depth"], d["box_width"], d["box_height"]
    box("Closed sturdy box", (-depth / 2, 0, height / 2), (depth, width, height), kraft, 0.09)
    box("Carton seam", (-depth / 2, 0, height + 0.005), (depth - 0.25, 0.08, 0.01), seam, 0)
    box("Tape on the box edge", (-depth / 2, -width / 2 - 0.01, 0.75), (5, 0.02, 1.5), tape, 0)
    box("Tape on the table", (-depth / 2, -width / 2 - 0.75, 0.01), (5, 1.5, 0.02), tape, 0)

    for count in d["stacks"]:
        base = count * d["book"][2]
        reach, rise = pose(d, base)
        books = _books(d, count)
        shelf = _shelf(d, base, reach, blue)
        arms, extras = _arms(d, base, reach, rise, (orange, green), tape)
        top = _check_fit(d, base, reach, shelf, arms, books)
        if count != d["stacks"][-1]:
            for part in (*books, *shelf, *arms, *extras):
                bpy.data.objects.remove(part, do_unlink=True)
    _figure(reach + 2.2, top)

    wood = material("Indigo work table", (0.16, 0.23, 0.30), (11, 11, 11), 0.008)
    box("Table", (0, 0, -1), (170, 170, 2), wood, 0.3)
    light((2, -17, 26), (0, 0, 9), 12000, 25)
    light((19, 9, 25), (0, 0, 9), 5600, 17)
