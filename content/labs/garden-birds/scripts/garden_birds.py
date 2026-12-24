"""Stage a closed window and a three-row record for counting garden birds.

Purpose: Give the family a recognisable example of the fixed garden view and the counting sheet.
Scope: Dimensions are in centimetres at desk scale. Two stylised birds represent individual identities
    in the example and the model shows the first snapshot. It uses no biological or flight simulation.
Usage: Run make model garden-birds for measured fit or make render garden-birds for the two views.
Outputs: Populate the shared scene and report opening size, pane fit, row fit and sample count totals.
Failure: Raise ValueError if panes do not close the view, rows do not fit or the example does not repeat a bird.
Used by: The standalone guide and the shared chapter and book art workflow.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world bounds from the object's eight bounding corners."""
    coordinates = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*coordinates))


def _feathers(name, center, radii, surface):
    """Place a matte oval for a body part without visible facets."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=center)
    part = bpy.context.object
    part.name = name
    part.scale = radii
    part.data.materials.append(surface)
    for polygon in part.data.polygons:
        polygon.use_smooth = True
    return part


def _bird(name, x, direction, perch, chest, hood, ink):
    """Build two differently coloured bird shapes above the same branch."""
    y = 8.4
    body = _feathers(f"{name} body", (x, y, perch + 1.3), (2.05, 0.83, 1.03), chest)
    head = _feathers(f"{name} head", (x + direction * 1.34, y, perch + 2.2), (0.90, 0.79, 0.88), hood)
    wing = _feathers(f"{name} wing", (x - direction * 0.33, y - 0.68, perch + 1.34), (1.45, 0.32, 0.53), hood)
    tail = _feathers(f"{name} tail", (x - direction * 2.02, y + 0.22, perch + 1.10), (1.31, 0.43, 0.27), hood)
    eye = _feathers(f"{name} eye", (x + direction * 1.63, y - 0.73, perch + 2.42), (0.15, 0.13, 0.16), ink)
    bpy.ops.mesh.primitive_cone_add(
        vertices=16,
        radius1=0.265,
        depth=0.65,
        location=(x + direction * 2.40, y - 0.06, perch + 2.12),
        rotation=(0, direction * pi / 2, 0),
    )
    beak = bpy.context.object
    beak.name = f"{name} beak"
    beak.data.materials.append(chest)
    feet = [box(f"{name} foot", (x + offset, y, perch + 0.20), (0.15, 0.50, 0.4), ink, 0.03) for offset in (-0.3, 0.45)]
    return [body, head, wing, tail, eye, beak, *feet]


def _window(d, trim):
    """Build a centred twin-pane window with a continuous closed surface."""
    w, h, z, t = (d[key] for key in ("window_width", "window_height", "window_base", "frame_width"))
    frame_y = 3
    for side in (-1, 1):
        box("Jamb", (side * (w - t) / 2, frame_y, z + h / 2), (t, 1.25, h), trim, 0.06)
        box("Rail", (0, frame_y, z + h / 2 + side * (h - t) / 2), (w - 2 * t, 1.25, t), trim, 0.055)
    box("Centre mullion", (0, frame_y, z + h / 2), (t, 1.25, h - 2 * t), trim, 0.05)
    box("Sill", (0, 2.3, z - 0.38), (w + 1, 3.1, 0.76), trim, 0.09)
    glass = bpy.data.materials.new("Clear closed glass")
    glass.use_nodes = True
    tree = glass.node_tree
    transparent = tree.nodes.new("ShaderNodeBsdfTransparent")
    tree.links.new(transparent.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    width = (w - 3 * t) / 2
    panes = [
        box("Closed pane", (side * (width + t) / 2, frame_y, z + h / 2), (width, 0.10, h - 2 * t), glass, 0)
        for side in (-1, 1)
    ]
    return panes


def _record(d, page, ruled, gold):
    """Place three small ruled cells on the recording sheet."""
    x, y = -6.4, -5.7
    width, depth = d["page_width"], d["page_depth"]
    box("Notebook cover", (x, y, 0.12), (width + 0.36, depth + 0.35, 0.24), ruled, 0.07)
    sheet = box("Recording page", (x, y, 0.26), (width, depth, 0.08), page, 0.03)
    rows = [
        box(f"Recording line {i + 1}", (x, y + 1.55 - i * 1.39, 0.302), (width - 1.7, 0.035, 0.004), ruled, 0)
        for i in range(d["rows"])
    ]
    box("Pencil", (3.4, -5.65, 0.20), (7.2, 0.31, 0.4), gold, 0.07).rotation_euler.z = 0.23
    return sheet, rows


def assemble() -> None:
    """Check that the fixed view and tally can show repeating individuals."""
    d = dimensions()
    oak = material("Honey oak", (0.56, 0.31, 0.12), (3, 7, 18), 0.022)
    ivory = material("Ivory white window trim", (0.87, 0.84, 0.71), (14, 14, 25), 0.010)
    page = material("Ivory notebook paper", (0.84, 0.88, 0.90), (25, 16, 23), 0.007)
    gold = material("Saffron feathers", (0.91, 0.57, 0.054), (17, 16, 10), 0.006)
    navy = material("Blue-black feathers", (0.045, 0.085, 0.13), (17, 16, 10), 0.006)
    rust = material("Robin red breast", (0.81, 0.21, 0.075), (17, 16, 10), 0.006)
    brown = material("Robin brown feathers", (0.25, 0.15, 0.095), (17, 16, 10), 0.006)
    ink = material("Dark eye", (0.015, 0.020, 0.025), (18, 19, 20), 0.005)
    sky = material("Soft blue outlook", (0.42, 0.63, 0.68), (7, 9, 6), 0.05)
    garden = material("Garden greenery", (0.105, 0.37, 0.22), (1, 1, 1), 0.13)
    panes = _window(d, ivory)
    sheet, rows = _record(d, page, navy, gold)
    box("Table under the notebook", (0, -6.1, -0.5), (68, 27, 1), oak, 0.16)
    box("Wall below the closed window", (0, 3, 1.62), (68, 1.3, 3.24), ivory, 0.06)
    box("Sky beyond both panes", (0, 24, 10), (74, 1, 37), sky, 0)
    _feathers("Garden bushes", (0, 17.6, 3.2), (60, 5, 6.4), garden)
    perch = 8.2
    box("Branch", (0, 8.4, perch - 0.36), (30, 0.88, 0.72), brown, 0.20)
    birds = [_bird("Yellow bird", -6.8, 1, perch, gold, navy, ink), _bird("Red bird", 6.2, -1, perch, rust, brown, ink)]
    bpy.context.view_layer.update()

    # Each bird must fit entirely inside its side of the window opening.
    for pane, parts in zip(panes, birds):
        x_range, _, z_range = _bounds(pane)
        wanted = (d["window_width"] - 3 * d["frame_width"]) / 2
        if not isclose(x_range[1] - x_range[0], wanted, abs_tol=0.00001):
            raise ValueError("Both panes must fill the measured openings")
        for part in parts:
            (left, right), _, (bottom, top) = _bounds(part)
            if not (x_range[0] < left < right < x_range[1] and z_range[0] < bottom < top < z_range[1]):
                raise ValueError(f"{part.name} crosses the window opening")
    sheet_x, sheet_y, _ = _bounds(sheet)
    for row in rows:
        (left, right), (near, far), _ = _bounds(row)
        if not (sheet_x[0] < left < right < sheet_x[1] and sheet_y[0] < near < far < sheet_y[1]):
            raise ValueError("The recording lines must fit inside the page")
    snapshot_ids = d["snapshots"]
    counts = [len(set(ids)) for ids in snapshot_ids]
    individuals = set().union(*snapshot_ids)
    if len(rows) != len(counts) or individuals != {1, 2} or counts != [2, 1, 1]:
        raise ValueError("Each recording line must match the illustrated observation sequence")
    print(
        f"Window {d['window_width']} × {d['window_height']} cm; panes {wanted:g} cm; {len(rows)} rows inside the page."
    )
    print(f"Snapshot counts {counts}; sum {sum(counts)}, maximum {max(counts)}, individuals {len(individuals)}.")
    light((-12, -9, 24), (0, 0, 6), 7400, 16)
    light((9, 13, 22), (0, 8, 9), 12000, 13)
