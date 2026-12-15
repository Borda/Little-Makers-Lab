"""Build the wall corner, the three step marks and the three people of the whistle test.

Purpose: Check that a wall corner hides the listener from every mark and keep the marks far from the listener's ears.
Scope: Work in centimetres from the prepared geometry. The wall is one solid block. A step is 45 cm. The people
    are simple figures sized for a five-year-old caller, a seated listener and an adult. The view freezes the
    second mark. It does not model sound, wind or the real surroundings.
Usage: Run make model whistle-signal or make render whistle-signal from the project root.
Outputs: Print measurements and leave the wall, marks and people in the shared Blender studio.
Failure: Reject a wall that is too short, a mark whose line of sight reaches the listener, a first mark nearer
    than the ear gap, or an adult who cannot see both children.
Used by: The studio for the whistle card and the chapter preview.
"""

from math import hypot

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material


def _inside_wall(d, x, y):
    """Tell whether a floor point lies within the plan of the wall."""
    return -d["wall_length"] <= x <= 0 and 0 <= y <= d["wall_depth"]


def _hidden(d, a, b, samples=2000):
    """Tell whether the straight line between two floor points passes through the wall."""
    return any(
        _inside_wall(d, a[0] + (b[0] - a[0]) * i / samples, a[1] + (b[1] - a[1]) * i / samples)
        for i in range(samples + 1)
    )


def _wall(d):
    """Raise one solid wall block with its south face on y = 0 and its east face on x = 0."""
    length, depth, height = d["wall_length"], d["wall_depth"], d["wall_height"]
    if length < d["min_wall"]:
        raise ValueError("The wall must be at least as long as the card requires")
    brick = material("Warm render", (0.74, 0.58, 0.42), (0.2, 0.2, 0.3), 0.3)
    roof = material("Grey roof", (0.34, 0.35, 0.38), (0.3, 0.3, 0.3), 0.2)
    block = box("Wall", (-length / 2, depth / 2, height / 2), (length, depth, height), brick, 1)
    box("Roof", (-length / 2, depth / 2, height + 8), (length + 20, depth + 20, 16), roof, 2)
    (x0, x1), (y0, y1), _ = mesh_bounds(block)
    if round(x1, 2) != 0 or round(y0, 2) != 0:
        raise ValueError("The south face and the east face must meet at the origin")
    print(f"Wall {x1 - x0:g} cm long, {y1 - y0:g} cm deep, corner at the origin")


def _ground(d):
    """Lay the lawn and the gravel strip along the wall."""
    lawn = material("Lawn", (0.27, 0.42, 0.2), (0.12, 0.12, 0.2), 0.6)
    gravel = material("Gravel", (0.72, 0.68, 0.58), (2, 2, 2), 0.2)
    box("Lawn", (-d["wall_length"] / 2, 0, -8), (d["lawn"], d["lawn"], 16), lawn, 1)
    box("Path", (-1100, -d["path_offset"], 0.4), (3200, 160, 0.8), gravel, 0.3)


def _stones(d):
    """Put one flat stone at each step mark on the path line and return their positions."""
    stone = material("River stone", (0.2, 0.21, 0.23), (1.5, 1.5, 1.5), 0.3)
    marks = []
    for count in d["steps"]:
        x = -count * d["step"]
        box(
            "Mark",
            (x, -d["path_offset"], d["stone_height"] / 2 + 0.8),
            (d["stone_width"], d["stone_width"], d["stone_height"]),
            stone,
            2,
        )
        marks.append((x, -d["path_offset"]))
        print(f"Mark at {count} steps: {-x:g} cm from the corner")
    return marks


def _person(name, position, height, colour, seated=False):
    """Stand a simple figure with legs, body, arms and head; the head top sits at the given height."""
    x, y = position
    cloth = material(f"{name} clothes", colour, (1, 1, 1), 0.1)
    skin = material(f"{name} skin", (0.86, 0.62, 0.48), (1, 1, 1), 0.05)
    head_r = height * 0.075
    shoulder = height - 2 * head_r
    hip = shoulder * (0.38 if not seated else 0.0)
    box(f"{name} body", (x, y, hip + (shoulder - hip) / 2), (height * 0.3, height * 0.17, shoulder - hip), cloth, 2)
    legs = material(f"{name} trousers", (0.17, 0.22, 0.38), (1, 1, 1), 0.1)
    if seated:
        box(f"{name} legs", (x + height * 0.15, y, 5), (height * 0.45, height * 0.2, 10), legs, 2)
    else:
        box(f"{name} legs", (x, y, hip / 2), (height * 0.22, height * 0.14, hip), legs, 2)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=head_r, location=(x, y, height - head_r))
    head = bpy.context.object
    head.name = f"{name} head"
    head.data.materials.append(skin)
    top = mesh_bounds(head)[2][1]
    if abs(top - height) > 0.1:
        raise ValueError(f"{name}: head top {top:.2f} cm, expected {height:g} cm")


def _people(d, marks):
    """Place the caller at the second mark, the listener behind the corner and the adult in view of both."""
    caller = marks[1]
    listener = (d["listener_x"], d["listener_y"])
    adult = (d["adult_x"], d["adult_y"])
    _person("Caller", caller, d["child_height"], (0.9, 0.3, 0.25))
    _person("Listener", listener, d["seated_height"], (0.2, 0.55, 0.75), seated=True)
    _person("Adult", adult, d["adult_height"], (0.35, 0.5, 0.3))
    return listener, adult


def _check(d, marks, listener, adult):
    """Verify the listener is hidden from every mark, far enough away and watched by the adult."""
    for count, mark in zip(d["steps"], marks, strict=True):
        if not _hidden(d, mark, listener):
            raise ValueError(f"The mark at {count} steps sees the listener")
        if _hidden(d, mark, adult):
            raise ValueError("The adult must see the mark at every distance")
        gap = hypot(mark[0] - listener[0], mark[1] - listener[1])
        around = hypot(mark[0], mark[1]) + hypot(listener[0], listener[1])
        print(f"{count} steps: hidden from the listener, straight gap {gap:.0f} cm, round the corner {around:.0f} cm")
    nearest = min(hypot(m[0] - listener[0], m[1] - listener[1]) for m in marks)
    if nearest < d["ear_gap_steps"] * d["step"]:
        raise ValueError("The first mark is too near the listener's ears")
    if _hidden(d, adult, listener):
        raise ValueError("The adult must see the listener")
    print(f"Nearest mark {nearest:.0f} cm from the listener, at least {d['ear_gap_steps'] * d['step']:g} cm")


def assemble() -> None:
    """Build the site, check the lines of sight and light the scene."""
    d = dimensions()
    _wall(d)
    _ground(d)
    marks = _stones(d)
    listener, adult = _people(d, marks)
    _check(d, marks, listener, adult)
    light((-1500, -2500, 3000), (-900, 100, 40), 160_000_000, 3000)
    light((2500, 1200, 2400), (-600, 100, 40), 70_000_000, 2200)
    # The shared framing keeps this camera. Its default clip range would cut the 20 m lane.
    bpy.ops.object.camera_add()
    camera = bpy.context.object
    camera.data.clip_end = 12_000
    bpy.context.scene.camera = camera
