"""Raise a child's thumb in front of a ball at the far end of a room.

Purpose: Check that a stretched arm leaves the ball in view and a bent arm hides it, and show the test site.
Scope: Blender assembles a fist with a raised thumb, a ball by a wall and a wooden floor in centimetres. The
    check compares widths along straight sight lines and counts the blurred edge of a near thumb as uncovered.
Usage: Run make model thumb-hides-ball or make render thumb-hides-ball from the repository root.
Outputs: Add the parts and lights to the shared studio and print the widths covered at the ball.
Failure: Raise ValueError if either arm gives the wrong result for the listed ages, steps or balls.
Used by: The local studio workflow for the illustrated opening of thumb-hides-ball.
"""

from math import isclose

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material

BALL_Y = 190.0


def _oval(name: str, center: tuple, radii: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Create one smooth volume."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = radii
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return obj


def _chain(points: list, radii: tuple, surface: bpy.types.Material) -> list:
    """Fill a bent finger with overlapping volumes from the first to the last radius."""
    parts = []
    spans = len(points) - 1
    for i in range(spans):
        for k in range(9):
            t = k / 8
            radius = radii[0] + (radii[1] - radii[0]) * (i + t) / spans
            spot = tuple(a + (b - a) * t for a, b in zip(points[i], points[i + 1]))
            parts.append(_oval("Finger", spot, (radius,) * 3, surface))
    return parts


def _fist(root: Vector, thumb_width: float) -> bpy.types.Object:
    """Close four fingers towards the palm and raise the thumb, with the thumb tip above the root."""
    skin = material("Warm skin", (0.73, 0.38, 0.22), (11, 11, 11), 0.004, 0.6)
    nail = material("Pale nail", (0.9, 0.62, 0.5), (11, 11, 11), 0.001, 0.4)
    half = thumb_width / 2
    parts = [
        _oval("Palm", (-0.7, 0.2, 0), (1.3, 2.3, 2.7), skin),
        _oval("Heel", (-0.2, -1.6, 0.4), (1.3, 1.5, 2), skin),
    ]
    for i, z in enumerate((1.95, 0.65, -0.65, -1.85)):
        short = 0.15 * max(0, i - 1)
        curl = [(-1, 2.3 - short, z), (0.7, 2.7 - short, z), (1.75, 1.6, z), (1.75, 0.2, z), (1.1, -0.55, z)]
        parts += _chain(curl, (0.74, 0.62), skin)
    parts += _chain([(-0.2, -1.5, 0.8), (0, -0.7, 2.7), (0, -0.4, 4.4), (0, -0.5, 6)], (1.0, half), skin)
    parts += _chain([(-0.5, -2, 0), (-0.9, -5.5, -0.4)], (1.75, 1.6), skin)
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    hand = parts[0]
    bpy.context.view_layer.objects.active = hand
    bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
    hand.name = "Raised thumb and fist"
    join = hand.modifiers.new("Join skin volumes", "REMESH")
    join.mode = "VOXEL"
    join.voxel_size = 0.07
    join.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=join.name)
    soften = hand.modifiers.new("Soften joints", "SMOOTH")
    soften.iterations = 8
    bpy.ops.object.modifier_apply(modifier=soften.name)
    hand.location = root
    _oval("Thumb nail", tuple(root + Vector((0.1, -0.5 - half * 0.72, 5.9))), (0.46, 0.2, 0.62), nail)
    return hand


def _sleeve(wrist: Vector, shoulder: Vector) -> None:
    """Dress the forearm from the wrist back to the shoulder."""
    knit = material("Green cotton knit", (0.13, 0.46, 0.2), (12, 12, 12), 0.03)
    along = shoulder - wrist
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=2.5, radius2=4.2, depth=along.length, location=(wrist + shoulder) / 2
    )
    sleeve = bpy.context.object
    sleeve.name = "Sleeve"
    sleeve.rotation_euler = along.to_track_quat("Z", "Y").to_euler()
    sleeve.data.materials.append(knit)
    bpy.ops.object.shade_smooth_by_angle()


def _room(diameter: float) -> bpy.types.Object:
    """Lay the ball on the floor against the skirting of a plain wall."""
    floorboards()
    face = BALL_Y + diameter / 2
    plaster = material("Pale plaster wall", (0.6, 0.72, 0.74), (6, 6, 6), 0.004)
    skirting = material("White painted skirting", (0.86, 0.86, 0.82), (6, 6, 6), 0.004)
    box("Back wall", (0, face + 6.2, 110), (900, 10, 220), plaster, 0.3)
    box("Skirting", (0, face + 0.6, 4), (900, 1.2, 8), skirting, 0.2)
    rubber = material("Sky blue rubber", (0.12, 0.42, 0.72), (9, 9, 9), 0.004, 0.4)
    return _oval("Ball", (0, BALL_Y, diameter / 2), (diameter / 2,) * 3, rubber)


def _covered(thumb: float, gap: float, distance: float) -> float:
    """Return the width that a thumb hides at the distance of the ball."""
    return thumb * distance / gap


def _hidden(thumb: float, gap: float, distance: float, pupil: float) -> float:
    """Return the width that no part of the pupil can see, without the blurred edge of the thumb."""
    return (thumb * distance - pupil * (distance - gap)) / gap


def _check(d: dict) -> tuple[float, float]:
    """Compare both arms for the shown child and for the extremes of age, steps and ball."""
    small, large = d["ball_range"]
    if not small <= d["ball_diameter"] <= large:
        raise ValueError("The shown ball must be one of the listed sizes")
    for who in (d["youngest"], d["oldest"]):
        if _covered(who["thumb"], who["arm"], who["distance"]) > 0.9 * small:
            raise ValueError("A stretched arm must leave both sides of the smallest ball in view")
        if _hidden(who["thumb"], who["bent"], who["distance"], d["pupil"]) < large:
            raise ValueError("A bent arm must hide the largest ball")
    far = _covered(d["thumb_width"], d["arm_gap"], d["ball_distance"])
    near = _hidden(d["thumb_width"], d["bent_gap"], d["ball_distance"], d["pupil"])
    if not 1.5 * far < d["ball_diameter"] < near / 1.2:
        raise ValueError("The two arms must differ clearly for the shown ball")
    return far, near


def assemble() -> None:
    """Check both arms and place the stretched one on the line from the eye to the ball."""
    d = dimensions()
    far, near = _check(d)
    ball = _room(d["ball_diameter"])
    eye = Vector((0, BALL_Y - d["ball_distance"], d["eye_height"]))
    aim = (Vector(ball.location) - eye).normalized()
    middle = eye + aim * d["arm_gap"]
    root = middle - Vector((0, -0.4, 4.8))
    hand = _fist(root, d["thumb_width"])
    _sleeve(root + Vector((-0.8, -4.2, -0.4)), eye + Vector((-14, -6, -20)))
    bpy.context.view_layer.update()
    lowest = min((ball.matrix_world @ v.co).z for v in ball.data.vertices)
    if not isclose(lowest, 0, abs_tol=0.01):
        raise ValueError(f"The ball floats {lowest:.2f} cm above the floor")
    height = middle.z - root.z
    tip = [v.co.x for v in hand.data.vertices if abs(v.co.z - height) < 0.2]
    width = max(tip) - min(tip)
    if not isclose(width, d["thumb_width"], abs_tol=0.35):
        raise ValueError(f"The modelled thumb is {width:.2f} cm wide on the sight line")
    light((-150, -170, 210), (0, 60, 20), 900000, 120)
    light((170, -60, 200), (0, 100, 20), 420000, 140)
    print(
        f"Thumb {width:.2f} cm wide covers {far:.1f} cm at the ball from {d['arm_gap']:g} cm and "
        f"fully hides {near:.1f} cm from {d['bent_gap']:g} cm, ball {d['ball_diameter']:g} cm at {d['ball_distance']:g} cm"
    )
