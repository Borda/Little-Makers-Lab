"""Assemble a marble track in a box lid and verify both positions of its pivoted switch.

Purpose: Give the illustrator a centimetre-scale view of how one pivoted flap splits a marble track into two paths.
Scope: Read dimensions from out/geometry.json. Position the lid, both folded rails, the divider, the folded flap on its
    split pin, the book below the upper end and one waiting marble in the shared Blender studio. Check static fit in
    both switch positions.
Usage: Run make model marble-diverter or make render marble-diverter at the repository root.
Outputs: Leave the first switch position in the saved studio scene and print the measurements used for the lab stamp.
Failure: Raise an error before publishing the scene when a piece no longer fits or a branch cannot be selected.
Used by: The standalone lab build and chapter artwork workflow for the Automation and logic chapter.
"""

from math import asin, cos, degrees, hypot, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _corners(parts, frame):
    """List the evaluated mesh corners of several parts in the frame of the track."""
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    inverse = frame.matrix_world.inverted()
    return [
        inverse @ part.evaluated_get(graph).matrix_world @ vertex.co
        for part in parts
        for vertex in part.evaluated_get(graph).data.vertices
    ]


def _require(conditions):
    """Name every failed fit at once."""
    failed = [name for name, holds in conditions.items() if not holds]
    if failed:
        raise ValueError("Check failed: " + "; ".join(failed))


def _sheet(name, outline, low, high, colour, parent):
    """Extrude a flat outline of card between two heights."""
    count = len(outline)
    vertices = [(x, y, z) for z in (low, high) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(colour)
    part.parent = parent
    return part


def _empty(name, parent=None):
    """Add a frame that carries several parts."""
    frame = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(frame)
    frame.parent = parent
    return frame


def _lid(d, track, card):
    """Set the floor of the lid and its four rims around the track."""
    half, length = d["lid_width"] / 2, d["lid_length"]
    rim, wall = d["lid_rim"], d["lid_thickness"]
    parts = {
        "Lid floor": ((0, length / 2, -wall / 2), (2 * half + 2 * wall, length + 2 * wall, wall)),
        "Lower rim": ((0, -wall / 2, rim / 2), (2 * half + 2 * wall, wall, rim)),
        "Upper rim": ((0, length + wall / 2, rim / 2), (2 * half + 2 * wall, wall, rim)),
        "Rim by A": ((-half - wall / 2, length / 2, rim / 2), (wall, length, rim)),
        "Rim by B": ((half + wall / 2, length / 2, rim / 2), (wall, length, rim)),
    }
    for name, (centre, size) in parts.items():
        box(name, centre, size, card, 0.03).parent = track


def _rails(d, track, golden, violet, tape):
    """Tape both rails and the notched divider to the floor of the lid."""
    gap, height, card = d["lane_width"] / 2, d["rail_height"], d["card_thickness"]
    length, divider = d["rail_length"], d["divider_length"]
    cut, lift = d["divider_cutout"]

    def on_track(name, centre, size, colour):
        part = box(name, centre, size, colour, 0)
        part.parent = track
        return part

    rails = []
    for side in (-1, 1):
        rails.append(
            on_track("Rail wall", (side * (gap + card / 2), length / 2, height / 2), (card, length, height), golden)
        )
        on_track("Rail foot", (side * (gap + height / 2), length / 2, card / 2), (height, length, card), golden)
        for y in (4, 15.5):
            on_track("Tape on a rail foot", (side * (gap + 1.6), y, card + 0.02), (1.7, 2, 0.03), tape)
    foot = divider - cut
    on_track("Divider wall", (0, foot / 2, height / 2), (card, foot, height), violet)
    on_track("Divider wall over the ears", (0, foot + cut / 2, (height + lift) / 2), (card, cut, height - lift), violet)
    on_track("Divider foot", (height / 2, foot / 2, card / 2), (height, foot, card), violet)
    on_track("Tape on the divider foot", (1.4, 2.6, card + 0.02), (1.7, 2, 0.03), tape)
    return rails


def _flap(d, track, red, metal):
    """Fold the flap from one strip: a double wall, two feet and two ears that overlap on the pin."""
    card, height = d["card_thickness"], d["rail_height"]
    length, tail, foot = d["flap_length"], d["flap_tail"], d["flap_foot"]
    start = d["flap_wall_start"]
    corner = d["flap_corner"][1]
    pivot = _empty("Flap", track)
    pivot.location = (0, d["pivot_from_rim"], 0)
    ears, feet, walls = [], [], []
    for layer, side in enumerate((-1, 1)):
        ear = [(-foot, -tail), (foot, -tail), (foot, start), (-foot, start)]
        ears.append(_sheet("Flap ear", ear, layer * card, (layer + 1) * card, red, pivot))
        edge = [(0, start), (side * foot, start), (side * foot, length - corner), (0, length)]
        feet.append(_sheet("Flap foot", edge[::side], 0, card, red, pivot))
        wall = [(0, start), (side * card, start), (side * card, length), (0, length)]
        walls.append(_sheet("Flap wall", wall[::side], 0, height, red, pivot))
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=d["pin_head"] / 2, location=(0, 0, 2 * card)
    )
    head = bpy.context.object
    head.name = "Split pin head"
    head.scale.z = 0.45
    head.parent = pivot
    head.data.materials.append(metal)
    for face in head.data.polygons:
        face.use_smooth = True
    return pivot, [*ears, *feet, *walls], walls


def _book(d, track, slope, green, paper):
    """Push a book under the upper end until its near edge carries the lid."""
    wall, length, top = d["lid_thickness"], d["lid_length"], d["book_height"]
    rest = length + 2 * wall - d["book_overlap"]
    front = -length / 2 + wall * (sin(slope) - cos(slope)) + rest * cos(slope)
    contact = track.matrix_world.inverted() @ Vector((0, front, top))
    _require(
        {
            "book touches the underside": abs(contact.z + wall) < 1e-3,
            "book lies below the lid": 0 < contact.y < length,
        }
    )
    width, depth = d["book_size"]
    centre = (2.5, front + depth / 2)
    for z in (0.06, top - 0.06):
        box("Book cover", (*centre, z), (width, depth, 0.12), green, 0)
    box("Book page block", (*centre, top / 2), (width - 0.4, depth - 0.4, top - 0.24), paper, 0.04)


def assemble() -> None:
    """Set both switch states against the same track and verify their usable exits."""
    d = dimensions()
    kraft = material("Cardboard lid", (0.56, 0.36, 0.19), (36, 36, 10), 0.008)
    golden = material("Golden cardstock", (0.95, 0.56, 0.13), (28, 28, 28), 0.004)
    violet = material("Violet cardstock", (0.40, 0.21, 0.56), (25, 25, 25), 0.004)
    red = material("Coral switch flap", (0.93, 0.19, 0.09), (30, 30, 30), 0.004)
    tape = material("Cream masking tape", (0.96, 0.82, 0.53), (40, 40, 40), 0.003)
    metal = material("Brass split pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.004)
    dark = material("Marker ink", (0.05, 0.10, 0.16), (28, 28, 28), 0.001)
    glass = material("Blue glass marble", (0.02, 0.27, 0.62), (4, 17, 7), 0.004, 0.19)
    green = material("Green book cloth", (0.16, 0.45, 0.29), (28, 28, 28), 0.004)

    gap, card, height = d["lane_width"] / 2, d["card_thickness"], d["rail_height"]
    radius = d["marble_diameter"] / 2
    pivot_y, wall = d["pivot_from_rim"], d["lid_thickness"]
    length, flap_length = d["lid_length"], d["flap_length"]
    slope = asin(d["book_height"] / (length + 2 * wall - d["book_overlap"]))

    # The lower edge of the lid rests on the table and the near edge of the book carries the upper end.
    track = _empty("Track")
    track.rotation_euler.x = slope
    track.location = (0, -length / 2, wall * (sin(slope) + cos(slope)))
    _lid(d, track, kraft)
    rails = _rails(d, track, golden, violet, tape)
    pivot, flap, flap_walls = _flap(d, track, red, metal)
    bpy.context.view_layer.update()
    _book(d, track, slope, green, tape)

    start_y = d["rail_length"] - d["start_from_rail_end"]
    box("Start mark", (0, start_y, 0.004), (1.6, 0.14, 0.008), dark, 0).parent = track
    for side, letter in zip((-1, 1), "AB"):
        bpy.ops.object.text_add(location=(side * gap / 2 + (0.7 if side > 0 else 0), 3.5, card + 0.045))
        sign = bpy.context.object
        sign.name = f"Letter {letter}"
        sign.data.body = letter
        sign.data.size = 3.8
        sign.data.offset = 0.05
        sign.data.extrude = 0.002
        sign.data.align_x = "CENTER"
        sign.data.align_y = "CENTER"
        sign.data.materials.append(dark)
        sign.parent = track
    legs = box("Split pin legs", (0, pivot_y, -wall - 0.03), (2 * d["pin_leg"], 0.4, 0.05), metal, 0)
    legs.parent = track

    # Fits that hold for every angle of the flap.
    cut, lift = d["divider_cutout"]
    divider_gap = pivot_y - d["divider_length"]
    wall_gap = d["flap_wall_start"] + divider_gap
    ear_reach = hypot(d["flap_foot"], d["flap_tail"])
    foot_room = divider_gap + cut
    lane = min(abs(corner.x) for corner in _corners(rails, track))
    under = min((track.matrix_world @ corner).z for corner in _corners([legs], track))
    _require(
        {
            "rails 12 cm apart": abs(lane - gap) < 1e-4,
            "rail feet inside the smallest lid": gap + height <= d["lid_minimum"][0] / 2,
            "rails inside the smallest lid": d["rail_length"] <= d["lid_minimum"][1],
            "ears clear the foot of the divider": ear_reach < foot_room,
            "ears pass below the divider": 2 * card < lift,
            "pin head clears both walls": d["pin_head"] / 2 < min(d["flap_wall_start"], divider_gap),
            "no gap at the pivot lets the marble through": wall_gap < 2 * radius,
            "straight flap clears the waiting marble": pivot_y + flap_length + radius < start_y,
            "rim is higher than the marble": d["lid_rim"] > 2 * radius,
            "open pin legs clear the table": under > 0,
        }
    )

    angle = asin((gap - card) / flap_length)
    for side, name in ((1, "B"), (-1, "A")):
        pivot.rotation_euler.z = -side * angle
        corners = _corners(flap, track)
        closure = gap - max(side * corner.x for corner in corners)
        # The marble needs room between the closed flap and the rail of the open side.
        open_side = gap + min(side * corner.x for corner in _corners(flap_walls, track))
        _require(
            {
                f"flap reaches the rail by {name}": -1e-4 <= closure < 0.2,
                f"open side opposite {name} takes the marble": open_side > 2 * radius,
                f"flap by {name} clears the start": max(corner.y for corner in corners) + radius < start_y,
            }
        )
        print(f"Flap by {name}: {degrees(angle):.1f}° from the middle line, tip {closure:.3f} cm from the rail")
    print(
        f"Each station {lane - card / 2:.2f} cm wide; {wall_gap:.2f} cm between flap and divider; ears reach "
        f"{ear_reach:.2f} of {foot_room:.2f} cm; pin legs {under:.2f} cm above the table; slope {degrees(slope):.1f}°"
    )

    # The checks use the start mark. In the picture the marble waits on the level table.
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=48, ring_count=24, radius=radius, location=(*d["marble_rest"], radius)
    )
    marble = bpy.context.object
    marble.name = "Glass marble"
    marble.data.materials.append(glass)
    for face in marble.data.polygons:
        face.use_smooth = True

    surface = material("Pale mist tabletop", (0.61, 0.73, 0.77), (12, 12, 12), 0.012, 0.74)
    box("Table", (0, 0, -1), (150, 150, 2), surface, 0.24)
    for position, power, size in [((-26, -25, 42), 17300, 25), ((29, 9, 33), 7600, 21)]:
        light(position, (0, 0, 2), power, size)
