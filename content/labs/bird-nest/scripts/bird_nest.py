"""Build the woven paper baskets used in the bird's nest comparison.

Purpose: Show how wide paper strips cross in the base and bend up to support narrow woven rows.
Scope: Make an example of each rim height from the same footprint and show the clay egg
    before the tilt. Measurements use centimetres. Paper is static, with no simulation of bending,
    adhesion or escape during the tilt trial.
Usage: Run make model bird-nest or make lab bird-nest from the project root.
Outputs: Add woven paper, a clay egg and a cardboard back to each setup in the shared Blender
    studio. Print measured dimensions, egg clearance and backing margins in the Blender log.
Failure: Raise ValueError if the bands have too little overlap or the baskets and eggs do not fit.
Used by: tools/studio.py prepares the two publication views of the basket comparison.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _ribbon(name, vertices, thickness, mat):
    """Make a paper ribbon from consecutive pairs of edge vertices."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    mesh.materials.append(mat)
    modifier = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 0
    return paper


def _base_strip(name, center_x, index, across_x, width, height, thickness, mat):
    """Create one alternating base strand with an upright tab at each end."""
    middle = width * (index - 1)
    half = width * 1.5
    support = thickness * 0.5
    # Match the orthogonal strand at each crossing one sheet thickness above or below.
    crossings = [(j * width, support + thickness * ((index + j + int(across_x)) % 2)) for j in (-1, 0, 1)]
    path = [(-half, height), (-half, support), *crossings, (half, support), (half, height)]
    vertices = []
    for along, z in path:
        for across in (middle - width / 2, middle + width / 2):
            x, y = (along, across) if across_x else (across, along)
            vertices.append((center_x + x, y, z))
    return _ribbon(name, vertices, thickness, mat)


def _band(name, center_x, side, row, width, thickness, mat):
    """Weave a perimeter band around alternating tabs on all four sides."""
    half = side / 2
    z = row * width
    corners = [(-half, -half), (half, -half), (half, half), (-half, half)]
    vertices = []
    for edge, (x0, y0) in enumerate(corners):
        x1, y1 = corners[(edge + 1) % len(corners)]
        for t in (0, 1 / 6, 0.5, 5 / 6):
            # Keep corners square and stagger the distance out at the centre of each tab.
            offset = 0 if t == 0 else thickness * (1 if (edge + row + int(t == 0.5)) % 2 else -1)
            x = x0 + t * (x1 - x0) + offset * (y1 - y0) / side
            y = y0 + t * (y1 - y0) - offset * (x1 - x0) / side
            vertices.extend([(center_x + x, y, z), (center_x + x, y, z + width)])
    return _ribbon(name, vertices + vertices[:2], thickness, mat)


def assemble() -> None:
    """Place the three rim heights and measure their fit with the same egg."""
    d = dimensions()
    thickness = d["paper_thickness"]
    width = d["tab_width"]
    side = 3 * width
    board_side, board_thickness, spacing = d["board_side"], d["board_thickness"], d["board_spacing"]
    overlap = d["band_length"] - 4 * (side + 2 * thickness)
    if overlap < 1.5 or spacing <= board_side:
        raise ValueError(f"Allow tape overlap and separate bases. Band overlap is {overlap:.2f} cm")
    paper_x = material("Brown kraft strips", (0.50, 0.30, 0.13), (11, 0.7, 12), 0.018)
    paper_y = material("Pale kraft strips", (0.69, 0.48, 0.25), (11, 0.8, 12), 0.018)
    palette = [
        material(f"Band {i}", color, (8, 0.6, 10), 0.016)
        for i, color in enumerate(((0.65, 0.35, 0.13), (0.55, 0.28, 0.095), (0.74, 0.43, 0.16)))
    ]
    clay = material("Matte pale blue clay", (0.25, 0.58, 0.66), (8, 8, 8), 0.018)
    board = material("Unpainted cardboard", (0.46, 0.30, 0.15), (10, 0.8, 1.2), 0.021)
    table = material("Dark blue tabletop", (0.065, 0.18, 0.28), (2, 8, 8), 0.073)
    box("Tabletop", (0, 0, -board_thickness - 0.5), (85, 85, 1), table, 0)
    for index, height in enumerate(d["rim_heights"]):
        center_x = (index - 1) * spacing
        backing = box(
            "Backing", (center_x, 0, -board_thickness / 2), (board_side, board_side, board_thickness), board, 0.021
        )
        floor = []
        for j in range(3):
            floor.extend(
                [
                    _base_strip(f"Base along {j}", center_x, j, True, width, height, thickness, paper_x),
                    _base_strip(f"Base across {j}", center_x, j, False, width, height, thickness, paper_y),
                ]
            )
        band_width = d["band_width"]
        rows = round(height / band_width)
        if not isclose(rows * band_width, height, abs_tol=0.005):
            raise ValueError("A ring must use whole bands")
        bands = [
            _band(f"Wall row {row + 1}", center_x, side, row, band_width, thickness, palette[row])
            for row in range(rows)
        ]
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32)
        egg = bpy.context.object
        egg.name = "Clay egg"
        for point in egg.data.vertices:
            # Taper one end to retain the shape when testing the long and short axes.
            point.co.y *= 1 - 0.22 * point.co.x
            point.co.z *= 1 - 0.22 * point.co.x
        egg.dimensions = (d["egg_length"], d["egg_diameter"], d["egg_diameter"])
        egg.location = (center_x, 0, d["egg_diameter"] / 2 + 2 * thickness)
        egg.data.materials.append(clay)
        for face in egg.data.polygons:
            face.use_smooth = True

        bpy.context.view_layer.update()
        backing_top = backing.location.z + backing.dimensions.z / 2
        base_bottom = min(obj.matrix_world.translation.z + min(v[2] for v in obj.bound_box) for obj in floor)
        if not isclose(base_bottom, backing_top, abs_tol=0.005):
            raise ValueError(f"Woven base must sit on its backing, measured gap {base_bottom - backing_top:.3f} cm")
        points = [obj.matrix_world @ vertex.co for obj in floor for vertex in obj.data.vertices]
        width_x = max(v.x for v in points) - min(v.x for v in points)
        width_y = max(v.y for v in points) - min(v.y for v in points)
        rim = max(v.co.z for v in bands[-1].data.vertices)
        margin = (min(backing.dimensions.x, backing.dimensions.y) - max(width_x, width_y)) / 2
        clearance = (min(width_x, width_y) - max(egg.dimensions.x, egg.dimensions.y)) / 2 - 1.5 * thickness
        if not all(isclose(v, side, abs_tol=0.005) for v in (width_x, width_y)) or not isclose(rim, height):
            raise ValueError("Check the assembled base width and height")
        if min(margin, clearance) <= 0:
            raise ValueError("The egg and woven base must fit within their supports")
        print(
            f"{rim:g} cm rim: {width_x:g} × {width_y:g} cm base; {margin:.2f} cm backing margin; "
            f"{clearance:.2f} cm egg clearance; {overlap:.2f} cm estimated band overlap"
        )

    light((-13, -16, 25), (0, 0, 0), 3900, 17)
    light((17, 15, 23), (0, 0, 0), 2650, 16)
