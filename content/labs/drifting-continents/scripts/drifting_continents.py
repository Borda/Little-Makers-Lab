"""Check three arrangements of paper cutouts of two continents.

Purpose: Illustrate the card-backed mainland outlines and check the coast-to-coast gaps.
Scope: Measure a simplified flat model in centimetres from out/geometry.json.
Usage: Run make model drifting-continents from the repository root.
Outputs: Add the backed cutouts and the marked coastline points to the Blender scene.
Failure: Raise if a fit overlaps or the expected count of nearby marks changes.
Used by: The drifting-continents lab and print opening.
"""

from math import dist, isclose, radians

import bpy
from studio import box, dimensions, light, material


def _piece(name: str, coast: list, thickness: float, colours: tuple) -> bpy.types.Object:
    """Give the traced coast a coloured paper face and the edge and back of its card.

    Colours hold the paper and the card.
    """
    count = len(coast)
    vertices = [(x, y, z) for z in (0, thickness) for x, y in coast]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    for i in range(count):
        j = (i + 1) % count
        faces.append((j, i, count + i, count + j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for colour in colours:
        mesh.materials.append(colour)
    for number, face in enumerate(mesh.polygons):
        face.material_index = int(number != 1)
    piece = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(piece)
    return piece


def _coast(piece: bpy.types.Object) -> list[tuple[float, float]]:
    """Read the ocean-facing outline vertices from the assembled object."""
    bpy.context.view_layer.update()
    evaluated = piece.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [
        (v.x, v.y)
        for v in (
            evaluated.matrix_world @ point.co for point in evaluated.data.vertices[: len(evaluated.data.vertices) // 2]
        )
    ]


def _crossings(coast: list[tuple[float, float]], y: float) -> list[float]:
    """Return horizontal slice intersections, including endpoints at the slice."""
    points: list[float] = []
    for (x0, y0), (x1, y1) in zip(coast, coast[1:] + coast[:1]):
        if min(y0, y1) <= y <= max(y0, y1):
            if y0 == y1:
                points.extend((x0, x1))
            else:
                points.append(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
    return points


def _clearance(west: list[tuple[float, float]], east: list[tuple[float, float]]) -> float:
    """Find the smallest west-to-east clearance between the two polygon outlines."""
    # Slice at every vertex height from either piece. Between these heights
    # the outer edges are linear, so a smaller gap cannot occur inside a band.
    clearances = []
    for y in {y for _, y in west + east}:
        left, right = _crossings(west, y), _crossings(east, y)
        if left and right:
            clearances.append(min(right) - max(left))
    return min(clearances)


def _check_trials(america: bpy.types.Object, africa: bpy.types.Object, d: dict) -> None:
    """Verify no overlap and three coastal gaps in every trial."""
    east = _coast(africa)
    for name, angle, y, extra, expected in (
        ("apart", 0, d["slide_y"], d["open_extra_gap"], 0),
        ("slid", 0, d["slide_y"], 0, 0),
        ("turned", d["turn_degrees"], d["turn_y"], 0, 2),
    ):
        america.location = (0, y, 0)
        america.rotation_euler.z = radians(angle)
        initial = _coast(america)
        required = d["coast_clearance"] + extra
        america.location.x = _clearance(initial, east) - required
        west = _coast(america)
        clearance = _clearance(west, east)
        gaps = [dist(west[i], east[j]) for i, j in zip(d["america"]["markers"], d["africa"]["markers"])]
        if not isclose(clearance, required, abs_tol=0.00001) or sum(gap <= d["near_gap"] for gap in gaps) != expected:
            raise ValueError(f"{name}: wrong coastline clearance or marker gaps: {clearance:g}, {gaps}")
        print(f"{name}: minimum shoreline gap {clearance:g} cm; mark gaps {[round(gap, 3) for gap in gaps]} cm")


def _ink_marks(coast: list, indices: list, side: int, thickness: float, ink: bpy.types.Material) -> None:
    """Mark each measurement endpoint on the coast with a dot and a numeral."""
    for number, index in enumerate(indices, start=1):
        x, y = coast[index]
        z = thickness + 0.006
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.200, depth=0.012, location=(x, y, z))
        bpy.context.object.name = f"Coast dot {number}"
        bpy.context.object.data.materials.append(ink)
        label = bpy.data.curves.new(f"Coast label {number}", "FONT")
        label.body = str(number)
        label.size = 1.6
        label.align_x = "CENTER"
        label.align_y = "CENTER"
        label.materials.append(ink)
        obj = bpy.data.objects.new(label.name, label)
        bpy.context.collection.objects.link(obj)
        inset_y = {(-1, 1): -0.33, (1, 3): 0.40}.get((side, number), 0)
        obj.location = (x + side * 1.15, y + inset_y, z)


def assemble() -> None:
    """Check all three positions and show the two separated cutouts."""
    d = dimensions()
    thickness = d["piece_thickness"]
    gold = material("Apricot paper", (0.80, 0.22, 0.035), (22, 23, 5), 0.009)
    green = material("Lime paper", (0.22, 0.48, 0.09), (22, 23, 5), 0.009)
    ink = material("Graphite marks", (0.016, 0.021, 0.019), (14, 14, 8), 0.001)
    card = material("Cereal box card", (0.42, 0.27, 0.14), (22, 23, 5), 0.009)
    america = _piece("South America", d["america"]["coast"], thickness, (gold, card))
    africa = _piece("Africa", d["africa"]["coast"], thickness, (green, card))
    _check_trials(america, africa, d)
    america.rotation_euler.z = 0
    america.location = (-d["opening_spread"], 0, 0)
    africa.location = (d["opening_spread"], 0, 0)
    _ink_marks(_coast(america), d["america"]["markers"], -1, thickness, ink)
    _ink_marks(_coast(africa), d["africa"]["markers"], 1, thickness, ink)
    table = material("Pale blue tabletop", (0.36, 0.60, 0.72), (12, 12, 8), 0.018)
    box("Table", (0, 0, -0.5), (140, 120, 1), table, 0.12)
    light((-20, -10, 32), (0, 0, 0), 5600, 27)
    light((20, 15, 22), (0, 0, 0), 2000, 30)
