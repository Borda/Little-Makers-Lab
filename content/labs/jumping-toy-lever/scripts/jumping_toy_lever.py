"""Model a soft toy on a board that rests on a rolled towel.

Purpose: Check that both towel places leave the toy's end down and that they move this end by different amounts.
Scope: The board is a rigid straight bar and the towel a firm cylinder on a flat floor. The masses serve only the
    check of the resting end. The jump, the softness of the towel and the strength of a pat need a physical trial.
    The scene uses centimetres throughout.
Usage: Run make model jumping-toy-lever or make render jumping-toy-lever from the repository root.
Outputs: Populate the shared studio with the springboard at its first setting, before the pat.
Failure: A board that rests on the wrong end, no room for the palm or too small a difference stops the model.
Used by: The local studio workflow for the jumping-toy-lever lab's illustrated opening.
"""

from math import atan, cos, degrees, pi, sin

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _tilt(radius: float, distance: float) -> float:
    """Lean of a board whose end is on the floor and which touches the roll at this distance along the board."""
    return 2 * atan(radius / distance)


def _check(d: dict, line: float) -> float:
    """Check one towel place and return how far the toy's end rises for each centimetre the hand's end drops."""
    length = d["board"][0]
    radius, toy_arm = d["towel_diameter"] / 2, length - line
    # Weight on the toy's side must win, or the hand would find its end already on the floor.
    turning = d["toy_mass"] * (toy_arm - d["toy_seat"]) + d["board_mass"] * (length / 2 - line)
    if turning <= 0.15 * d["toy_mass"] * length:
        raise ValueError(f"The toy's end does not stay down with the towel {line:g} cm from the hand's end")
    if line - radius < d["palm"]:
        raise ValueError("The palm would hit the board above the towel")
    lean = _tilt(radius, toy_arm)
    if degrees(lean) > 15:
        raise ValueError("The toy would slide off the board")
    drop, rise = length * sin(lean), length * sin(_tilt(radius, line))
    if drop < 5:
        raise ValueError("The raised end is too low for a pat")
    print(
        f"Towel {line:g} cm from the hand's end: lean {degrees(lean):.1f}°, "
        f"hand's end drops {drop:.1f} cm, toy's end rises {rise:.1f} cm"
    )
    return rise / drop


def _part(name: str, location: tuple, size: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Add one smooth ellipsoid of the soft toy."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=location, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _toy() -> list[bpy.types.Object]:
    """Sew a seated bear, 16 units tall and 12 wide, with its seat at the origin and facing forwards."""
    fur = material("Brown toy fabric", (0.42, 0.2, 0.08), (30, 30, 30), 0.05)
    pale = material("Tan toy fabric", (0.78, 0.6, 0.38), (30, 30, 30), 0.05)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    parts = [
        _part("Teddy body", (0, 0, 4.6), (4.4, 3.6, 4.6), fur),
        _part("Tummy", (0, -2.4, 4.6), (2.7, 1.6, 3), pale),
        _part("Teddy head", (0, -0.6, 11.4), (4, 3.4, 3.4), fur),
        _part("Muzzle", (0, -3.6, 10.8), (1.9, 1.3, 1.2), pale),
        _part("Nose", (0, -4.8, 11.3), (0.6, 0.4, 0.4), dark),
    ]
    for side in (-1, 1):
        parts += [
            _part("Ear", (side * 2.9, -0.4, 14.5), (1.5, 1, 1.5), fur),
            _part("Eye", (side * 1.45, -3.6, 12.5), (0.36, 0.3, 0.42), dark),
            _part("Arm", (side * 4.4, -0.8, 5.4), (1.6, 1.8, 2.5), fur),
            _part("Foot", (side * 2.7, -4.2, 1.6), (1.7, 2.6, 1.6), fur),
        ]
    return parts


def _towel(d: dict, x: float) -> None:
    """Roll the towel into a spiral across the board and close it with a rubber band near each end."""
    radius, half = d["towel_diameter"] / 2, d["towel_length"] / 2
    cloth = material("Teal terry towel", (0.05, 0.5, 0.45), (18, 18, 18), 0.06)
    band = material("Yellow rubber band", (0.95, 0.65, 0.05), (8, 8, 8), 0.004)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=radius - 0.2, depth=2 * half - 0.3, location=(x, 0, radius), rotation=(pi / 2, 0, 0), vertices=96
    )
    core = bpy.context.object
    core.name = "Towel core"
    core.data.materials.append(material("Shaded terry towel", (0.02, 0.24, 0.22), (18, 18, 18), 0.03))
    turns, layer = 4, 0.42
    points = []
    for i in range(64 * turns + 1):
        angle = 2 * pi * i / 64
        r = radius - layer * (turns - angle / (2 * pi)) * 1.15
        points.append((max(r, 0.15) * cos(angle), max(r, 0.15) * sin(angle)))
    mesh = bpy.data.meshes.new("Rolled towel")
    rows = [(x + px, y, radius + pz) for px, pz in points for y in (-half, half)]
    mesh.from_pydata(rows, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(rows) - 2, 2)])
    mesh.update()
    roll = bpy.data.objects.new("Rolled towel", mesh)
    bpy.context.collection.objects.link(roll)
    mesh.materials.append(cloth)
    thick = roll.modifiers.new("Terry", "SOLIDIFY")
    thick.thickness = 0.26
    for face in mesh.polygons:
        face.use_smooth = True
    for side in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=radius + 0.02,
            minor_radius=0.16,
            location=(x, side * (half - 3), radius),
            rotation=(pi / 2, 0, 0),
            major_segments=96,
        )
        ring = bpy.context.object
        ring.name = "Rubber band"
        ring.data.materials.append(band)


def assemble() -> None:
    """Check both towel places, then pose the first one with the toy waiting for the pat."""
    d = dimensions()
    length, width, thickness = d["board"]
    if d["towel_length"] <= width or not d["towel_diameter"] <= d["toy_height"]:
        raise ValueError("The towel must reach across the board")
    if d["toy_width"] / 2 > d["toy_seat"] or d["toy_height"] < 5:
        raise ValueError("The toy must sit fully on the board and be too large for a child's mouth")
    blue, red = (_check(d, d[key]) for key in ("blue_line", "red_line"))
    if red < 2.5 * blue:
        raise ValueError("The two towel places must differ clearly")

    radius, contact = d["towel_diameter"] / 2, length - d["blue_line"]
    lean = _tilt(radius, contact)
    wood = material("Warm pine board", (0.82, 0.5, 0.2), (0.3, 8, 12), 0.01)
    # The board and its toy are built level, with the toy's lower end at the origin, and then leaned together.
    parts = [box("Springboard", (length / 2, 0, thickness / 2), (length, width, thickness), wood, 0.2)]
    for name, colour, line in (("Blue", (0.03, 0.2, 0.75), "blue_line"), ("Red", (0.8, 0.04, 0.03), "red_line")):
        ink = material(f"{name} crayon", colour, (12, 12, 12), 0)
        size = (d["line_width"], width + 0.02, thickness + 0.02)
        parts.append(box(f"{name} line", (length - d[line], 0, thickness / 2), size, ink, 0.2))
    scale = d["toy_height"] / 16
    seat = Matrix.Translation((d["toy_seat"], 1, thickness - 0.15)) @ Matrix.Scale(scale, 4)
    bpy.context.view_layer.update()
    toy = _toy()
    bpy.context.view_layer.update()
    for part in toy:
        part.matrix_world = seat @ part.matrix_world
    shift = Matrix.Translation(Vector((-length / 2, 0, 0))) @ Matrix.Rotation(-lean, 4, "Y")
    for part in [*parts, *toy]:
        part.matrix_world = shift @ part.matrix_world
    _towel(d, contact - length / 2)
    floorboards(0)
    light((-30, -45, 60), (0, 0, 3), 42000, 36)
    light((40, -10, 50), (0, 0, 3), 16000, 30)
