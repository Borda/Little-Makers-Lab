"""Stage the taped film and the glasses in front of the white display.

Purpose: Check that one lens shows the whole film and that the three areas stay separate.
Scope: Draw the parts lying ready on the table in centimetres, without predicting any hue.
Usage: Run make model colours-in-clear-tape or make render colours-in-clear-tape.
Outputs: Draw the film with one and three layers of tape, folded glasses and a white LCD.
Failure: Raise ValueError if the areas overlap or the film leaves the view through one lens.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import copysign, cos, hypot, radians, sin, tau

import bpy
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _clear(name: str) -> bpy.types.Material:
    """Give a clear plastic part its own finish."""
    finish = bpy.data.materials.new(name)
    finish.use_nodes = True
    clear_wall(finish)
    return finish


def _turn(parts: list, place: tuple, angle: float) -> None:
    """Lay a group of parts built at the origin at its place on the table."""
    bpy.ops.object.empty_add(location=(0, 0, 0))
    pivot = bpy.context.object
    for part in parts:
        part.parent = pivot
    pivot.location = place
    pivot.rotation_euler.z = radians(angle)


def _display(width: float, height: float, frame: bpy.types.Material) -> None:
    """Stand the white display on its foot at the back of the table."""
    screen = material("White display face", (0.88, 0.89, 0.91), (9, 9, 9), 0)
    middle = height / 2 + 2.6
    box("LCD case", (0, 0, middle), (width + 1.6, 0.9, height + 1.6), frame, 0.3)
    box("White display", (0, -0.46, middle), (width, 0.06, height), screen, 0)
    box("LCD neck", (0, 0.2, 1.4), (3.2, 0.6, 2.6), frame, 0.1)
    box("LCD foot", (0, -0.4, 0.2), (10, 6, 0.4), frame, 0.15)


def _film(d: dict) -> list:
    """Stack one and three layers on the film and mark them with dots."""
    ink = material("Black marker ink", (0.01, 0.02, 0.03), (9, 9, 9), 0)
    film, strip = _clear("Clear film"), bpy.data.materials.new("Clear tape")
    strip.use_nodes = True
    liquid(strip, (0.96, 0.95, 0.87), index=1.5, ripple=0)
    width, height, thick = d["film_width"], d["film_height"], d["film_thickness"]
    parts = [box("Clear film", (0, 0, thick / 2), (width, height, thick), film, 0)]
    for x, count in ((0, 1), (d["patch_pitch"], 3)):
        for layer in range(count):
            z = thick + (layer + 0.5) * d["tape_thickness"]
            parts.append(
                box("Tape layer", (x, 0.4, z), (d["tape_width"], d["tape_height"], d["tape_thickness"]), strip, 0)
            )
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.17, depth=0.01, location=(x + (layer - (count - 1) / 2) * 0.55, -1.8, thick + 0.01)
            )
            bpy.context.object.data.materials.append(ink)
            parts.append(bpy.context.object)
    return parts


def _oval(name: str, x: float, z: float, size: tuple, finish: bpy.types.Material, rim: float) -> bpy.types.Object:
    """Draw a rounded lens outline, as a round wire for the rim or as a thin filled plate."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D" if rim else "2D"
    if rim:
        curve.bevel_depth = rim
    else:
        curve.fill_mode, curve.extrude = "BOTH", 0.08
    spline = curve.splines.new("POLY")
    spline.points.add(63)
    spline.use_cyclic_u = True
    for index, point in enumerate(spline.points):
        across, along = cos(tau * index / 64), sin(tau * index / 64)
        px = copysign(abs(across) ** 0.55, across) * size[0] / 2
        py = copysign(abs(along) ** 0.55, along) * size[1] / 2
        point.co = (px, py, 0, 1)
    obj = bpy.data.objects.new(name, curve)
    obj.location = (x, 0, z)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(obj)
    return obj


def _glasses(width: float, height: float, frame: bpy.types.Material) -> list:
    """Lay the folded glasses on their arms with both lenses up."""
    lens = bpy.data.materials.new("Tinted sunglass lens")
    lens.use_nodes = True
    liquid(lens, (0.46, 0.52, 0.51), index=1.5, ripple=0)
    top = 1.2
    parts = [box("Glasses bridge", (0, 0.5, top), (1.4, 0.4, 0.35), frame, 0.12)]
    for side in (-1, 1):
        x = side * (width + 1.2) / 2
        parts.append(_oval("Sunglass lens", x, top, (width, height), lens, 0))
        parts.append(_oval("Rim", x, top, (width + 0.3, height + 0.3), frame, 0.2))
        # Each folded arm rests on the table behind the lenses and carries them.
        parts.append(box("Folded arm", (side * 0.2, side * 0.5, 0.3 + (side > 0) * 0.42), (10.6, 0.5, 0.3), frame, 0.1))
        parts.append(box("Hinge", (side * 5.65, 0.5, 0.75), (0.4, 0.6, 1.0), frame, 0.1))
    return parts


def assemble() -> None:
    """Check the view through one lens, then lay the parts ready for the test."""
    d = dimensions()
    diagonal = hypot(d["film_width"], d["film_height"])
    view = min(d["lens_width"], d["lens_height"]) * d["eye_to_film"] / d["eye_to_lens"]
    if not d["tape_width"] < d["patch_pitch"] or not 2 * d["patch_pitch"] + d["tape_width"] < d["film_width"]:
        raise ValueError("The three areas must stay separate on the film.")
    if not d["tape_height"] < d["film_height"] or not diagonal < min(view, d["screen_height"]):
        raise ValueError("The turned film must fit within the view through one lens and the screen.")
    print(
        f"Film diagonal {diagonal:.1f} cm; view through one lens {view:.1f} cm; screen {d['screen_height']:g} cm high."
    )

    table = material("Dusty teal table", (0.22, 0.4, 0.43), (12, 12, 15), 0.007)
    frame = material("Dark display chassis", (0.042, 0.071, 0.088), (12, 12, 12), 0.002)
    box("Table", (0, 0, -1), (90, 90, 2), table, 0.05)
    _display(d["screen_width"], d["screen_height"], frame)
    _turn(_film(d), (6, -10, 0.01), 8)
    _turn(_glasses(d["lens_width"], d["lens_height"], frame), (-7, -9.5, 0), -6)
    light((-14, -22, 30), (0, -6, 2), 5200, 18)
    light((18, -4, 26), (0, -6, 2), 3000, 18)
