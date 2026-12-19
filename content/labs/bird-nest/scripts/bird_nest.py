"""Build the woven paper baskets used in the bird's nest comparison.

Purpose: Show how wide paper strips cross in the base and bend up to support narrow woven rows.
Scope: Make an example of each rim height from the same footprint and show the clay egg
    before the tilt. Also check the optional egg-carton nest: a bare and a cotton-lined cup for
    the drop test, for two assumed cup widths, with the smaller clay egg resting inside.
    Measurements use centimetres. Paper, pulp and cotton are static, with no simulation of bending,
    adhesion, the drop or escape during the tilt trial.
Usage: Run make model bird-nest or make lab bird-nest from the project root.
Outputs: Add woven paper, a clay egg and a cardboard back to each setup in the shared Blender
    studio. Print measured dimensions, egg clearance and backing margins in the Blender log.
    The carton cups stay hidden from renders.
Failure: Raise ValueError if the bands have too little overlap, the baskets and eggs do not fit,
    or the small egg cannot drop into a carton cup and rest below its rim.
Used by: tools/studio.py prepares the two publication views of the basket comparison.
"""

from math import cos, hypot, isclose, pi, sin

import bpy
from geometry import check_length, mesh_bounds, mesh_object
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


def _clay_egg(size, location, mat):
    """Shape a smooth clay egg of the given length and width, lying along the x axis."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32)
    egg = bpy.context.object
    egg.name = "Clay egg"
    for point in egg.data.vertices:
        # Taper one end to retain the shape when testing the long and short axes.
        point.co.y *= 1 - 0.22 * point.co.x
        point.co.z *= 1 - 0.22 * point.co.x
    egg.dimensions = (size[0], size[1], size[1])
    egg.location = location
    egg.data.materials.append(mat)
    for face in egg.data.polygons:
        face.use_smooth = True
    return egg


def _inner_radius(z, d, mouth):
    """Read the inside radius of a carton cup at a height above the table."""
    wall, top = d["cup_wall"], max(d["cup_rims"])
    floor = d["cup_floor"] / 2
    return floor + (mouth / 2 - floor) * (z - wall) / (top - wall)


def _carton_cup(name, center, rim, d, mouth, mat):
    """Build a closed carton cup with a flat floor, tapered walls and a rim trimmed at the given height."""
    wall, sides = d["cup_wall"], 64
    rings = [
        (0, _inner_radius(wall, d, mouth) + wall),
        (rim, _inner_radius(rim, d, mouth) + wall),
        (rim, _inner_radius(rim, d, mouth)),
        (wall, _inner_radius(wall, d, mouth)),
    ]
    cx, cy, cz = center
    vertices = [
        (cx + r * cos(2 * pi * k / sides), cy + r * sin(2 * pi * k / sides), cz + z)
        for z, r in rings
        for k in range(sides)
    ]
    vertices += [(cx, cy, cz + wall), (cx, cy, cz)]
    faces = [
        (ring * sides + k, ring * sides + (k + 1) % sides, (ring + 1) * sides + (k + 1) % sides, (ring + 1) * sides + k)
        for ring in range(3)
        for k in range(sides)
    ]
    inner, outer = len(vertices) - 2, len(vertices) - 1
    faces += [(3 * sides + k, 3 * sides + (k + 1) % sides, inner) for k in range(sides)]
    faces += [((k + 1) % sides, k, outer) for k in range(sides)]
    return mesh_object(name, vertices, faces, mat)


def _wall_gap(egg, d, mouth, rim):
    """Measure the smallest sideways gap between the egg and the cup wall below the rim."""
    centre = egg.location
    gaps = []
    for vertex in egg.data.vertices:
        point = egg.matrix_world @ vertex.co
        if point.z <= rim:
            radial = hypot(point.x - centre.x, point.y - centre.y)
            gaps.append(_inner_radius(point.z, d, mouth) - radial)
    return min(gaps)


def _carton_nests(clay, d) -> None:
    """Measure bare and lined carton cups for the drop test and the trimmed rims for the tilt test.

    The cups stand beside the paper baskets and stay hidden, so the opening render is unchanged.
    Raise ValueError when the egg cannot pass the mouth, wedges on the taper or sits above the rim.
    """
    pulp = material("Grey moulded pulp", (0.47, 0.45, 0.41), (14, 14, 14), 0.03)
    cotton = material("Cotton wool", (0.93, 0.93, 0.90), (30, 30, 30), 0.05, 0.95)
    length, width = d["small_egg"]
    wall, layer, drop, top = d["cup_wall"], d["cotton_layer"], d["drop_height"], max(d["cup_rims"])
    parts = []
    for row, mouth in enumerate(d["cup_mouths"]):
        y = 2 * d["board_side"] + row * d["cup_spacing"]
        mouth_gap = mouth - length
        if mouth_gap < 0.5:
            raise ValueError(f"A lying egg needs room to drop into the cup, mouth gap {mouth_gap:.2f} cm")
        readings = []
        for column, lining in enumerate((0, layer)):
            x = (column - 0.5) * d["cup_spacing"]
            cup = _carton_cup("Carton cup", (x, y, 0), top, d, mouth, pulp)
            parts.append(cup)
            if lining:
                bpy.ops.mesh.primitive_cone_add(
                    vertices=64,
                    radius1=_inner_radius(wall, d, mouth),
                    radius2=_inner_radius(wall + lining, d, mouth),
                    depth=lining,
                    location=(x, y, wall + lining / 2),
                )
                bpy.context.object.name = "Cotton wool lining"
                bpy.context.object.data.materials.append(cotton)
                parts.append(bpy.context.object)
            landing = wall + lining
            egg = _clay_egg((length, width), (x, y, landing + width / 2), clay)
            parts.append(egg)
            bpy.context.view_layer.update()
            (low, high), _, (bottom, rim) = mesh_bounds(cup)
            check_length("Cup rim height", rim - bottom, top)
            gap = _wall_gap(egg, d, mouth, top)
            above_centre = top - (landing + width / 2)
            if gap < 0 or above_centre <= 0:
                raise ValueError(f"The egg must rest on the floor below the rim, wall gap {gap:.2f} cm")
            if landing + drop <= top:
                raise ValueError("Release the egg above the rim so it falls clear into the cup")
            readings.append((gap, above_centre, landing + drop, high - low))
        (bare_gap, bare_rim, bare_release, outside), (lined_gap, lined_rim, lined_release, _) = readings
        rims = ", ".join(f"{rim:g} cm {rim - wall - width / 2:+.2f}" for rim in d["cup_rims"])
        margin = (d["board_side"] - outside) / 2
        if margin <= 0:
            raise ValueError("The taped cup must fit on its card")
        print(
            f"Carton cup, {mouth:g} cm mouth: {outside:.2f} cm outside at the rim, {margin:.2f} cm card margin, "
            f"{mouth_gap:.2f} cm wider than the {length:g} cm egg; bare {bare_gap:.2f} cm wall gap, rim "
            f"{bare_rim:.2f} cm above the egg centre, release {bare_release:.2f} cm; lined {lined_gap:.2f} cm wall gap, "
            f"rim {lined_rim:.2f} cm above the egg centre, release {lined_release:.2f} cm; "
            f"trimmed rims against the bare egg centre: {rims}"
        )
    for part in parts:
        part.hide_render = True
        part.hide_set(True)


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
        egg = _clay_egg(
            (d["egg_length"], d["egg_diameter"]), (center_x, 0, d["egg_diameter"] / 2 + 2 * thickness), clay
        )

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

    _carton_nests(clay, d)
    light((-13, -16, 25), (0, 0, 0), 3900, 17)
    light((17, 15, 23), (0, 0, 0), 2650, 16)
