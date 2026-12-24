"""Check that the small box slides far enough inside the large box to focus a magnifier near and far.

Purpose: Check the nesting clearance, the lens height, the slide range for the stated focal lengths,
    and the grip and overlap at both ends of the slide.
Scope: Work in centimetres from the prepared geometry. Treat the magnifier as a thin lens whose centre lies
    0.5 cm in front of the front wall and use 1/f = 1/u + 1/v for the sharp screen position. The rim is
    traced 4.5 cm above the bottom, 2 mm above the centre of the screen window. The screen is
    tracing paper taped inside the front wall of the small box. The child measures the gap between the inner
    face of the large box's front wall and the front of the small box. The view freezes the near test. It does
    not simulate brightness, sharpness, depth of focus or lens faults.
Usage: Run make model focus-box-camera or make render focus-box-camera from the project root.
Outputs: Print measurements and leave the camera focused on the window frame 1 m away.
Failure: Reject boxes that do not nest, a lens that hits the table or lid, or a focus outside the slide range.
Used by: The studio for the focus box camera card and the chapter preview.
"""

from math import pi

import bpy
from geometry import beveled_cylinder, mesh_bounds
from playroom import floorboards
from studio import box, dimensions, light, material


def _focus(f, u):
    """Return the lens-to-screen distance that gives a sharp image of an object u cm away."""
    return f * u / (u - f)


def _axis(d):
    """Keep the measured lens height close to the centre of the screen window."""
    centre = d["wall"] + d["window_bottom"] + d["window_height"] / 2
    if abs(d["lens_height"] - centre) > 0.3:
        raise ValueError("Keep the lens within 3 mm of the height of the screen centre")
    return d["lens_height"]


def _outer(d, shell, lid):
    """Build the large box with its rear wall and the rear edge of its lid cut away."""
    t, length, width, height = d["wall"], d["outer_length"], d["outer_width"], d["outer_height"]
    parts = [box("Outer floor", (length / 2, 0, t / 2), (length, width, t), shell, 0)]
    for side in (-1, 1):
        parts.append(box("Outer side", (length / 2, side * (width - t) / 2, height / 2), (length, t, height), shell, 0))
    front = box("Outer front", (t / 2, 0, height / 2), (t, width - 2 * t, height), shell, 0)
    hole = d["lens"] - d["hole_margin"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=hole / 2, depth=2, rotation=(0, pi / 2, 0))
    cutter = bpy.context.object
    cutter.location = (t / 2, 0, _axis(d))
    cut = front.modifiers.new("Lens hole", "BOOLEAN")
    cut.object = cutter
    cut.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = front
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    skirt, top = d["outer_skirt"], height + t
    box("Lid", ((length - t) / 2, 0, height + t / 2), (length + t, width + 2 * t, t), lid, 0)
    box("Lid front", (-t / 2, 0, top - skirt / 2), (t, width + 2 * t, skirt), lid, 0)
    for side in (-1, 1):
        box("Lid side", ((length - t) / 2, side * (width + t) / 2, top - skirt / 2), (length + t, t, skirt), lid, 0)
    return front, top - skirt


def _inner(d, gap, shell, paper):
    """Build the small box with its lid taped on, a window in the front and the rear wall cut away."""
    t, length, width, height = d["wall"], d["inner_length"], d["inner_width"], d["inner_height"]
    x0, z0 = t + gap, t
    parts = [box("Inner floor", (x0 + length / 2, 0, z0 + t / 2), (length, width, t), shell, 0)]
    for side in (-1, 1):
        centre = (x0 + length / 2, side * (width - t) / 2, z0 + height / 2)
        parts.append(box("Inner side", centre, (length, t, height), shell, 0))
    low, high = z0 + d["window_bottom"], z0 + d["window_bottom"] + d["window_height"]
    half, edge = d["window_width"] / 2, width / 2 - t
    parts.append(box("Frame below", (x0 + t / 2, 0, (z0 + t + low) / 2), (t, 2 * edge, low - z0 - t), shell, 0))
    parts.append(
        box("Frame above", (x0 + t / 2, 0, (high + z0 + height) / 2), (t, 2 * edge, z0 + height - high), shell, 0)
    )
    for side in (-1, 1):
        centre = (x0 + t / 2, side * (half + edge) / 2, (low + high) / 2)
        parts.append(box("Frame side", centre, (t, edge - half, high - low), shell, 0))
    screen = box(
        "Tracing paper", (x0 + t + 0.01, 0, (low + high) / 2), (0.02, d["paper_width"], d["paper_height"]), paper, 0
    )
    parts.append(screen)
    skirt, top = d["inner_skirt"], z0 + height + t
    parts.append(
        box("Inner lid", (x0 + length / 2, 0, z0 + height + t / 2), (length + 2 * t, width + 2 * t, t), shell, 0)
    )
    parts.append(box("Inner lid end", (x0 - t / 2, 0, top - skirt / 2), (t, width + 2 * t, skirt), shell, 0))
    for side in (-1, 1):
        centre = (x0 + length / 2, side * (width + t) / 2, top - skirt / 2)
        parts.append(box("Inner lid side", centre, (length + 2 * t, t, skirt), shell, 0))
    if top - skirt <= high or d["paper_width"] / 2 > edge or (low + high - d["paper_height"]) / 2 < z0 + t:
        raise ValueError("Keep the window below the lid edge and the paper inside the small box")
    return parts, screen


def _lens(d, axis, tape):
    """Tape a hand magnifier flat on the front wall with its handle to one side."""
    radius, rim, x = d["lens"] / 2, d["lens_rim"], -d["lens_offset"]
    plastic = material("Teal plastic", (0.05, 0.45, 0.41), (20, 20, 20), 0.002, 0.35)
    grip = material("Yellow plastic", (0.95, 0.53, 0.08), (20, 20, 20), 0.002, 0.35)
    glass = material("Lens glass", (0.72, 0.86, 0.92), (4, 4, 4), 0.0005, 0.04)
    bpy.ops.mesh.primitive_torus_add(
        major_segments=64, minor_segments=16, major_radius=radius - rim, minor_radius=rim, location=(x, 0, axis)
    )
    frame = bpy.context.object
    frame.name = "Lens rim"
    frame.rotation_euler = (0, pi / 2, 0)
    frame.data.materials.append(plastic)
    beveled_cylinder("Lens", (x, 0, axis), radius - rim, 2 * rim * 0.6, glass, horizontal=True)
    length = d["handle_length"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32,
        radius=d["handle_radius"],
        depth=length,
        location=(x, -radius - length / 2, axis),
        rotation=(pi / 2, 0, 0),
    )
    handle = bpy.context.object
    handle.name = "Handle"
    handle.data.materials.append(grip)
    for z in (axis + radius - rim, axis - radius + rim):
        box("Tape on rim", (x / 2 - 0.05, 0, z), (abs(x) + 0.2, 2, 1.6), tape, 0.02)
    return mesh_bounds(handle)


def _scene(d):
    """Stand the camera on books on a table and put a window frame 1 m in front of the lens."""
    maple = material("Maple", (0.72, 0.48, 0.27), (0.2, 9, 6), 0.009)
    wall = material("Cream wall", (0.86, 0.82, 0.72), (3, 3, 3), 0.002)
    white = material("Window frame", (0.95, 0.95, 0.93), (8, 8, 8), 0.002, 0.4)
    sky = material("Sky", (0.55, 0.75, 0.95), (1, 1, 1), 0, 0.9)
    length, depth = d["table"]
    stack, each = d["books"], d["books"] / 3
    pages = material("Book pages", (0.93, 0.88, 0.74), (4, 4, 40), 0.004)
    for i, colour in enumerate(((0.75, 0.13, 0.09), (0.05, 0.4, 0.2), (0.35, 0.22, 0.62))):
        cover = material(f"Book cover {i}", colour, (10, 10, 10), 0.003)
        low = i * each - stack
        box("Pages", (17, 0, low + each / 2), (31, 18, each - 0.6), pages, 0)
        for z in (low + 0.15, low + each - 0.15):
            box("Cover", (17, 0, z), (32, 19, 0.3), cover, 0)
        box("Spine", (17, -9.35, low + each / 2), (32, 0.3, each), cover, 0)
    box("Table", (length / 2 - 95, 0, -stack - 1.5), (length, depth, 3), maple, 0.3)
    floorboards(-stack - 76)
    face = -d["lens_offset"] - d["near"]
    width, height = d["window"]
    low, high = d["sill"], d["sill"] + height
    box("Wall left", (face - 3, -width / 2 - 60, 60), (6, 120, 280), wall, 0)
    box("Wall right", (face - 3, width / 2 + 200, 60), (6, 400, 280), wall, 0)
    box("Wall below", (face - 3, 0, (low - 90) / 2), (6, width, low + 90), wall, 0)
    box("Wall above", (face - 3, 0, (high + 200) / 2), (6, width, 200 - high), wall, 0)
    for z in (low + 3, high - 3, (low + high) / 2):
        box("Frame bar", (face - 3, 0, z), (6, width, 6), white, 0.2)
    for y in (-width / 2 + 3, width / 2 - 3, 0):
        box("Frame post", (face - 3, y, (low + high) / 2), (6, 6, height), white, 0.2)
    box("Sky", (face - 300, 0, 60), (2, 800, 600), sky, 0)
    box("Sky beside", (face - 156, 250, 60), (290, 2, 600), sky, 0)
    light((face - 120, 0, 90), (0, 0, 5), 90000, 120)
    light((60, -80, 90), (10, 0, 5), 60000, 80)
    light((40, 70, 70), (10, 0, 5), 25000, 60)


def _place(d, f, u, shell, paper, lens_x, outer_inner):
    """Slide the small box to the sharp position and measure the gap, grip and overlap."""
    v = _focus(f, u)
    gap = v - d["lens_offset"] - 2 * d["wall"]
    parts, screen = _inner(d, gap, shell, paper)
    front = min(mesh_bounds(p)[0][0] for p in parts if p.name.startswith("Frame"))
    rear = max(mesh_bounds(p)[0][1] for p in parts)
    measured = front - outer_inner
    to_screen = mesh_bounds(screen)[0][0] - lens_x
    grip = rear - d["outer_length"]
    overlap = d["outer_length"] - front
    if abs(to_screen - v) > 0.02 or abs(measured - gap) > 1e-4:
        raise ValueError(f"Screen at {to_screen:.2f} cm, expected {v:.2f} cm")
    if grip < d["grip"] or overlap < d["overlap"]:
        raise ValueError(f"f {f} cm, object {u} cm: grip {grip:.1f} cm or overlap {overlap:.1f} cm too small")
    print(
        f"f {f:g} cm, object {u / 100:g} m: lens to screen {v:.2f} cm, gap {measured:.2f} cm, "
        f"grip {grip:.1f} cm, overlap {overlap:.1f} cm"
    )
    return parts, measured


def assemble() -> None:
    """Check nesting, lens height and focus range, then keep the near test for the opening view."""
    d = dimensions()
    t = d["wall"]
    shell = material("Blue shoebox", (0.07, 0.32, 0.68), (14, 14, 14), 0.004)
    lid = material("White lid", (0.86, 0.85, 0.8), (14, 14, 14), 0.004)
    orange = material("Orange shoebox", (0.9, 0.38, 0.08), (14, 14, 14), 0.004)
    paper = material("Tracing paper", (0.93, 0.93, 0.88), (30, 30, 30), 0.001, 0.5)
    tape = material("Yellow tape", (1.0, 0.67, 0.03), (12, 12, 12), 0.006)
    front, skirt_low = _outer(d, shell, lid)
    outer_inner = mesh_bounds(front)[0][1]
    axis = _axis(d)
    side = (d["outer_width"] - 2 * t - d["inner_width"] - 2 * t) / 2
    headroom = d["outer_height"] - (t + d["inner_height"] + t)
    if side <= 0 or side > 2 or headroom <= 0:
        raise ValueError("The small box must slide inside the large one with up to 2 cm play each side")
    print(f"Nesting: {side:.2f} cm play each side, {headroom:.2f} cm headroom, axis {axis:.2f} cm above the table")
    for size in [*d["lens_range"], d["lens"]]:
        low, high, hole = axis - size / 2, axis + size / 2, size - d["hole_margin"]
        if low <= 0 or high >= skirt_low or hole <= 0:
            raise ValueError(f"A {size:g} cm lens must clear the table and the lid edge")
        print(f"{size:g} cm lens: {low:.2f} cm above table, {skirt_low - high:.2f} cm below lid edge, hole {hole:g} cm")
    handle = _lens(d, axis, tape)
    if handle[2][0] <= 0:
        raise ValueError("The handle must clear the table")
    print(f"Handle sticks out {-handle[1][0] - d['outer_width'] / 2 - t:.1f} cm beside the box")
    shifts = {}
    for f in d["focal_lengths"]:
        gaps = []
        for u in (d["far"], d["near"]):
            parts, gap = _place(d, f, u, orange, paper, -d["lens_offset"], outer_inner)
            gaps.append(gap)
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)
        shifts[f] = gaps[1] - gaps[0]
        print(f"f {f:g} cm: screen moves {shifts[f]:.2f} cm back from far to near")
    if min(shifts.values()) < d["min_shift"]:
        raise ValueError("The near and far positions are too close to measure")
    _place(d, d["focal"], d["near"], orange, paper, -d["lens_offset"], outer_inner)
    _scene(d)
