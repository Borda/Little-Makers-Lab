"""Build the cardboard grabber and check its mirrored linkage and lift aisle.

Purpose: Model a central drawbar that acts symmetrically without crossing the cup opening.
Scope: Centimetres. Nominal rigid geometry only; tape, pin play and grip force need a real trial.
Usage: Run make model reaching-grabber.
Outputs: Scene for the opening and measured operating limits for the guide.
Failure: A blocked aisle, a reversed linkage or inconsistent spacing stops the model.
Used by: The Blender studio and the local drawing generator.
"""

from itertools import pairwise
from math import atan2, cos, hypot, pi, sin, sqrt
from typing import Any

Dimensions = dict[str, Any]


def pose(d: Dimensions, angle: float) -> tuple[float, float, float]:
    """Return drawbar coordinate and the upper connector position at one jaw angle."""
    radius, lever = d["pivot_offset"], d["coupler_x"]
    length = hypot(lever - d["slider_open"], radius)
    x, y = lever * cos(angle), radius - lever * sin(angle)
    return x - sqrt(length**2 - y**2), x, y


def _check(d: Dimensions) -> float:
    """Check that the stops and the three cup locations yield a fair nominal comparison."""
    target = d["slider_open"] - d["stroke"]
    poses = [(step / 1000, pose(d, step / 1000)) for step in range(111)]
    if not all(a[1][0] > b[1][0] for a, b in pairwise(poses)):
        raise ValueError("The drawbar changes direction within the usable stroke")
    angle, _ = next((angle, shape) for angle, shape in poses if shape[0] <= target)
    cup_radius = d["cup_diameter"] / 2
    for distance in d["measurements"][:1]:
        x = distance + d["grip_x"]
        if x - cup_radius <= d["coupler_x"] + d["link_half_width"]:
            raise ValueError("The cup enters the link corridor")
        open_gap = 2 * (d["pivot_offset"] - d["jaw_half_width"])
        gap = 2 * (d["pivot_offset"] - (x * sin(angle) + d["jaw_half_width"]) / cos(angle))
        if not gap < d["cup_diameter"] < open_gap:
            raise ValueError("Nearby cup does not fit the tested open and closed range")
        print(f"{distance:g} cm cup: open gap {open_gap:.2f} cm, closed nominal gap {gap:.2f} cm")
    far = d["measurements"][-1] + d["grip_x"]
    # Find the closest point of the fully closed inner edge to the far cup centre.
    tip = d["jaw_front"]
    along = max(d["jaw_rear"], min(tip, far * cos(angle) + d["pivot_offset"] * sin(angle)))
    x = along * cos(angle) - d["jaw_half_width"] * sin(angle)
    y = d["pivot_offset"] - along * sin(angle) - d["jaw_half_width"] * cos(angle)
    gap_far = hypot(far - x, y) - cup_radius
    if gap_far <= 0:
        raise ValueError("The beyond-reach cup intersects the jaw")
    edge = d["measurements"][1] + d["grip_x"]
    print(f"{d['measurements'][1]:g} cm cup: closed tips stop {edge - tip * cos(angle):.2f} cm short of its centre")
    _check_stops(d, angle)
    if hypot(d["slider_width"] / 2, d["board"] * 1.5) >= d["tube_radius"] - d["tube_wall"]:
        raise ValueError("The rear of the drawbar cannot enter the tube")
    if not d["shaft_radius"] < d["bore_radius"] < d["jaw_half_width"] / 2:
        raise ValueError("The pivot bore needs running clearance and an intact cardboard border")
    overlap = d["tube_end"] - d["deck_rear"]
    print(
        f"Far cup clearance {gap_far:.2f} cm; drawbar stroke {d['stroke']:.2f} cm; tube-to-deck overlap {overlap:.2f} cm."
    )
    return angle


def _check_stops(d: Dimensions, angle: float) -> None:
    """Check that both stops, the bridges, the links and the shared pin stay apart through the pull."""
    rear, front = (x + side * d["bridge_length"] / 2 for x, side in zip(d["guide_x"], (1, 1), strict=True))
    slope = hypot(d["pivot_offset"], d["coupler_x"] - d["slider_open"]) / d["pivot_offset"]
    link_gap = d["slider_open"] - d["link_half_width"] * slope - (front + d["stroke"] + d["tab_length"])
    rear_gap = front - d["bridge_length"] - d["tab_length"] - d["stroke"] - rear
    pin_gap = d["slider_open"] - d["stroke"] - d["shaft_radius"] - d["deck_front"]
    swing = d["pivot_offset"] - d["jaw_rear"] * sin(angle) + d["jaw_half_width"] * cos(angle)
    if min(link_gap, rear_gap, pin_gap, d["deck_width"] / 2 - swing) <= 0:
        raise ValueError("A stop, link, pin or jaw meets a neighbouring part")
    print(
        f"Clearances: stop to link {link_gap:.2f} cm, stop to rear bridge {rear_gap:.2f} cm, "
        f"shared pin to base {pin_gap:.2f} cm, jaw heel inside base {d['deck_width'] / 2 - swing:.2f} cm"
    )


def assemble() -> dict[str, float]:
    """Assemble the open pincer, stops, return band and cup over a flat test surface."""
    import bpy
    from geometry import cardboard_ring, check_length, insulated_lead, mesh_extent, smooth_cylinder
    from studio import box, dimensions, material

    d = dimensions()
    angle = _check(d)
    card, radius, pivot = d["board"], d["tube_radius"], d["pivot_offset"]
    start, end = d["grip_x"], d["tube_end"]
    tube_z = radius + 0.02
    centre_z = tube_z + card / 2
    brown = material("Kraft card", (0.66, 0.43, 0.24), (25, 30, 65), 0.01)
    blue = material("Blue cardboard jaws", (0.10, 0.32, 0.59), (38, 45, 37), 0.006)
    yellow = material("Yellow links", (0.81, 0.53, 0.09), (20, 33, 72), 0.006)
    brass = material("Brass split pins", (0.60, 0.40, 0.12), (52, 50, 58), 0.004)
    green = material("Teal cardboard slider", (0.10, 0.45, 0.40), (38, 45, 37), 0.006)
    paper = material("Purple paper bridges", (0.45, 0.33, 0.78), (12, 14, 14), 0.004)
    pale = material("Paper cup", (0.96, 0.91, 0.76), (12, 14, 14), 0.004)
    red = material("Elastic band", (0.52, 0.14, 0.07), (12, 14, 14), 0.005)

    tube = cardboard_ring("Mailing tube", (0, 0, 0), radius, d["tube_wall"], end - start, brown)
    tube.rotation_euler.y = pi / 2
    tube.location = (start, 0, tube_z)
    slot_start = d["deck_rear"]
    slot_width = card + 0.02
    cut = box(
        "Slot cut",
        ((slot_start + end + 0.1) / 2, 0, tube_z),
        (end + 0.1 - slot_start, 2 * radius + 0.2, slot_width),
        brown,
        0,
    )
    opening = tube.modifiers.new("Opposed base slots", "BOOLEAN")
    opening.operation = "DIFFERENCE"
    opening.object = cut
    bpy.context.view_layer.objects.active = tube
    bpy.ops.object.modifier_apply(modifier=opening.name)
    bpy.data.objects.remove(cut, do_unlink=True)
    board_mid_x = (d["deck_rear"] + d["deck_front"]) / 2
    base = box(
        "Head base",
        (board_mid_x, 0, centre_z - card / 2),
        (d["deck_front"] - d["deck_rear"], d["deck_width"], card),
        brown,
        0.02,
    )

    check_length("Slot engagement", end - mesh_extent(base, 0)[0], end - slot_start)
    check_length("Base thickness", mesh_extent(base, 2)[1] - mesh_extent(base, 2)[0], card)

    def pin(name: str, x: float, y: float, level: float) -> None:
        """Show the rounded head of a brass split pin."""
        smooth_cylinder(name, (x, y, level), 2 * d["shaft_radius"], 0.09, brass, sides=18)

    slider_x, joint_x, joint_y = pose(d, 0)
    jaw_mid = (d["jaw_front"] + d["jaw_rear"]) / 2
    for side in (-1, 1):
        box(
            "Cardboard jaw",
            (jaw_mid, side * pivot, centre_z + card / 2),
            (d["jaw_front"] - d["jaw_rear"], 2 * d["jaw_half_width"], card),
            blue,
            0.03,
        )
        pin("Fixed pivot", 0, side * pivot, centre_z + card)
        dx, dy = joint_x - slider_x, side * joint_y
        link = box(
            "Link to the slider",
            (slider_x + dx / 2, dy / 2, centre_z + (1.5 + (side + 1) / 2) * card),
            (hypot(dx, dy) + 2 * d["link_half_width"], 2 * d["link_half_width"], card),
            yellow,
            0.02,
        )
        link.rotation_euler.z = atan2(dy, dx)
        pin("Jaw-link pivot", joint_x, dy, centre_z + (2 + (side + 1) / 2) * card)

    box(
        "Drawbar",
        (slider_x - d["slider_length"] / 2 + d["slider_front"], 0, centre_z + card / 2),
        (d["slider_length"], d["slider_width"], card),
        green,
        0.02,
    )
    pin("Shared drawbar pin", slider_x, 0, centre_z + 3 * card)
    # Each bridge is one strip of thin card: two flat feet, two short walls and a top over the slider.
    thin, foot, top = 0.04, 1.2, centre_z + card + d["guide_clearance"]
    wall_y = d["slider_width"] / 2 + d["guide_clearance"]
    for x in d["guide_x"]:
        for side in (-1, 1):
            box(
                "Bridge foot",
                (x, side * (wall_y + foot / 2), centre_z + thin / 2),
                (d["bridge_length"], foot, thin),
                paper,
                0,
            )
            box(
                "Bridge wall",
                (x, side * wall_y, (centre_z + top) / 2),
                (d["bridge_length"], thin, top - centre_z),
                paper,
                0,
            )
        box("Bridge", (x, 0, top), (d["bridge_length"], 2 * wall_y + thin, thin), paper, 0)
    front = max(d["guide_x"])
    for x in (
        front - d["bridge_length"] / 2 - d["tab_length"] / 2,
        front + d["bridge_length"] / 2 + d["stroke"] + d["tab_length"] / 2,
    ):
        box("Travel stop", (x, 0, centre_z + 1.5 * card), (d["tab_length"], d["slider_width"], card), yellow, 0.01)
    # The closed band sits in the outer notches, one strand over the jaws and bridge and one below the jaws.
    edge = pivot + d["jaw_half_width"] - 0.15
    heel = d["jaw_rear"] + 0.4
    over = [(-edge, card), (-pivot, card + 0.08), (-wall_y, 0.42), (wall_y, 0.42), (pivot, card + 0.08), (edge, card)]
    insulated_lead("Return band", [(heel - 0.05, y, centre_z + z) for y, z in over], red)
    insulated_lead("Return band", [(heel + 0.15, y, centre_z + z + 0.02) for y, z in over], red)
    # The internal rope meets the slider ahead of its rear edge. The pull tab stays outside the tube.
    insulated_lead(
        "Pull cord",
        [
            (start, 0, centre_z),
            (end, 0, centre_z),
            (slider_x + d["slider_front"] - d["slider_length"] + d["string_inset"], 0, centre_z + card),
        ],
        pale,
    )
    box("Pull tab", (start - 1.5, 0, centre_z), (3, 2, card), yellow, 0.04)
    cardboard_ring("Empty paper cup", (-9.0, 13.0, 0.01), d["cup_diameter"] / 2, 0.08, 9.0, pale)
    box("Table surface", (-14, 0, -0.5), (68, 34, 1), pale, 0.06)
    return {"drawbar_travel": d["stroke"], "jaw_angle_radians": angle}
