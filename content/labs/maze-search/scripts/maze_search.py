"""Build the tabletop backtracking map and check its drawn network.

Purpose: Give the lab opening an editable paper maze with a counter on the start.
Scope: Dimensions are centimetres. The edges between marked points form a connected
    tree, with adjacent points one move apart. This model measures the board and
    its traversable spans. Which search order a child finds easier needs a trial.
Usage: Run make model maze-search or make render maze-search from the repository root.
Outputs: Populate the shared Blender studio and print the map's point and edge counts.
Failure: Raise ValueError before export on overlapping marks or malformed geometry.
Used by: The shared studio during local geometry and illustrated lab builds.
"""

from math import hypot, isclose

from geometry import beveled_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the maze fits the paper and that every corridor spans one move."""
    d = dimensions()
    step = d["spacing"]
    width, length, paper_z = d["paper"]
    points = [((x - 2) * step, (1.5 - y) * step) for x, y in d["points"]]
    size = d["counter"]
    start, goal = points[0], points[-1]
    forest = [{index} for index in range(len(points))]
    if len(set(points)) != len(points) or not 0 < size < step:
        raise ValueError("The points must be distinct and the counter must fit between them")
    for x, y in points:
        if abs(x) + size / 2 > width / 2 or abs(y) + size / 2 > length / 2:
            raise ValueError("Each counter pose must fit on the paper")

    paper = material("White drawing paper", (0.9, 0.89, 0.85), (10, 10, 16), 0.013)
    marker = material("Teal marker line", (0.005, 0.17, 0.12), (17, 17, 17), 0.013)
    orange = material("Orange wooden cube", (0.8, 0.15, 0.008), (11, 14, 14), 0.019)
    table = material("Slate blue tabletop", (0.1, 0.25, 0.36), (4, 4, 11), 0.01)
    box("Paper", (0, 0, paper_z / 2), (width, length, paper_z), paper, 0.009)
    for left, right in d["edges"]:
        (x1, y1), (x2, y2) = points[left], points[right]
        dx, dy = abs(x1 - x2), abs(y1 - y2)
        if dx and dy or not isclose(hypot(dx, dy), step, abs_tol=0.00001):
            raise ValueError("A corridor must join two orthogonal neighbours")
        if forest[left] is forest[right]:
            raise ValueError("The teaching map must have no loops")
        # Merge components as each corridor joins its two endpoints.
        merged = forest[left] | forest[right]
        for point in merged:
            forest[point] = merged
        box(
            "Marker corridor",
            ((x1 + x2) / 2, (y1 + y2) / 2, paper_z + 0.005),
            (max(dx, 0.3), max(dy, 0.3), 0.01),
            marker,
            0.002,
        )
    if len(forest[0]) != len(points):
        raise ValueError("The starting point must reach each branch and the goal")

    for x, y in points[1:-1]:
        beveled_cylinder("Marker point", (x, y, paper_z + 0.011), 0.45, 0.021, marker)
    for angle in (-0.7854, 0.7854):
        mark = box("Goal cross", (*goal, paper_z + 0.013), (0.3, 2.2, 0.021), marker, 0.008)
        mark.rotation_euler.z = angle
    box("Wooden cube", (*start, paper_z + size / 2), (size,) * 3, orange, 0.11)
    box("Table", (0, 0, -1), (90, 90, 2), table, 0.1)
    print(f"Maze fit: {len(points)} distinct points; {len(d['edges'])} corridors of {step:g} cm; connected, no loops")
    print(f"Cube footprint: {size:g} cm square; narrowest paper margin: {length / 2 - 1.5 * step - size / 2:.3f} cm")
    light((-26, -20, 34), (0, 0, 0), 15000, 14)
    light((24, 22, 30), (0, 0, 0), 7000, 14)
