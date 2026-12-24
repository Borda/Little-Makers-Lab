"""Build the tabletop card ratchet and check how its standing strip meets the teeth.

Purpose: Check the toothed wheel on its split pin, the raised centre and the strip that stands beside one tooth.
Scope: Read nominal centimetre dimensions. The strip is a thin beam held at its foot and free at the other end.
    Holding force, spring back and friction depend on the card and are outside the static model.
Usage: Run make model cardboard-ratchet from the repository root.
Outputs: Add the geometry, material and lights to the opening scene and print tooth, strip and fit measurements.
Failure: Raise ValueError if the dimensions leave no contact, turning clearance or room on the base.
Used by: tools/studio.py during geometry verification and illustrated lab builds.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from geometry import smooth_cylinder
from studio import box, dimensions, light, material

# Smallest gap in centimetres between parts that must pass each other.
MARGIN = 0.15
# Largest bend of the card surface, as a share of its length, that this check accepts.
MAX_STRAIN = 0.01
# The split pin legs must reach this far below the base to fold flat.
MIN_FOLD = 0.5


def _rim(d: dict) -> list[tuple[float, float]]:
    """Return tooth tips and roots anticlockwise from the bottom tip, relative to the pin.

    Each tip drops straight towards the pin to its root. A sloping edge then climbs to the next tip.
    """
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    angles = [-pi / 2 + tooth * 2 * pi / d["teeth"] for tooth in range(d["teeth"])]
    return [(r * cos(angle), r * sin(angle)) for angle in angles for r in (outer, inner)]


def _plate(name: str, outline: list, bore: list, heights: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Raise a flat ring between an outline and a bore that has the same number of points."""
    count = len(outline)
    vertices = [(x, y, z) for z in heights for x, y in [*outline, *bore]]
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces += [
            (i, j, j + 2 * count, i + 2 * count),
            (i + count, i + 3 * count, j + 3 * count, j + count),
            (i, i + count, j + count, j),
            (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
        ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _bend(d: dict) -> tuple[float, float]:
    """Return how far a passing tooth pushes the strip's free end and the largest surface strain."""
    outer, radius, free = d["wheel_diameter"] / 2, d["contact_radius"], d["strip_free"]
    reach = sqrt(outer**2 - radius**2)
    push = strain = 0.0
    for step in range(101):
        across = reach * step / 100
        arm = free - across
        aside = sqrt(outer**2 - across**2) - radius
        push = max(push, aside * (3 * free - arm) / (2 * arm))
        strain = max(strain, 1.5 * d["strip"][2] * aside / arm**2)
    return push, strain


def _check(d: dict) -> None:
    """Check the contact, the bend, the clearances and the room for both strip positions."""
    outer, inner, radius = d["wheel_diameter"] / 2, d["root_diameter"] / 2, d["contact_radius"]
    (cx, cy), (length, height, _) = d["wheel_centre"], d["strip"]
    base_length, base_width, base_depth = d["base"]
    (foot_length, foot_width), spacer = d["tab"], d["spacer"][2]
    lift, thickness = base_depth + spacer, d["wheel_thickness"]
    pitch = pi / d["teeth"]
    next_edge = min(inner, outer) * cos(pitch)
    foot_gap = length - foot_length - sqrt(outer**2 - radius**2)
    bore = d["hole_diameter"] / 2 * cos(pitch) - d["brad_diameter"] / 2
    legs = d["pin_leg_length"] - lift - thickness
    push, strain = _bend(d)
    if not isclose(d["strip_free"], length - foot_length, abs_tol=1e-6):
        raise ValueError("The foot must start where the free part of the strip ends")
    if not inner + MARGIN < radius < outer - MARGIN:
        raise ValueError("The strip's end must meet the straight edge between its root and its tip")
    if height <= spacer + thickness:
        raise ValueError("The standing strip must be taller than the raised wheel")
    if radius <= next_edge or foot_gap < MARGIN or bore <= 0 or legs < MIN_FOLD:
        raise ValueError("Leave room for the turning teeth and enough leg to fold under the base")
    if strain > MAX_STRAIN:
        raise ValueError("A passing tooth bends the strip too sharply")
    near_edge = cy - radius - foot_width
    # On the left side the strip's end rests on the slope, where the slope crosses the strip's line.
    root = inner * cos(2 * pitch)
    left_end = inner * sin(2 * pitch) * (outer - radius) / (outer - root)
    if (
        abs(cx) + outer >= base_length / 2
        or cy + outer >= base_width / 2
        or near_edge <= -base_width / 2
        or cx + length >= base_length / 2
        or cx - left_end - length <= -base_length / 2
    ):
        raise ValueError("The wheel and the strip must fit on the base with the strip on either side")
    print(
        f"{d['teeth']} teeth; straight edge {outer - inner:.2f} cm; the strip's end meets it {outer - radius:.2f} cm "
        f"from the tip; bore clearance {bore:.3f} cm; wheel {lift:.2f} cm above the table under a strip "
        f"{base_depth + height:.2f} cm high; pin legs {legs:.2f} cm below the base"
    )
    print(
        f"Passing tooth: the strip's end moves up to {push:.2f} cm aside, surface strain {strain:.2%}; "
        f"the foot starts {foot_gap:.2f} cm outside the teeth"
    )


def assemble() -> None:
    """Place the wheel with one straight edge towards the child and stand the strip against it."""
    d = dimensions()
    _check(d)
    (cx, cy), (base_length, _, base_depth) = d["wheel_centre"], d["base"]
    length, height, thin = d["strip"]
    foot_length, foot_width = d["tab"]
    hole, pin = d["hole_diameter"] / 2, d["brad_diameter"] / 2
    lift, thickness = base_depth + d["spacer"][2], d["wheel_thickness"]
    board = material("Kraft cardboard", (0.50, 0.30, 0.15), (22, 23, 24), 0.005)
    gear = material("Blue card", (0.07, 0.36, 0.62), (22, 22, 24), 0.004)
    coral = material("Coral card", (0.78, 0.13, 0.06), (20, 20, 26), 0.004)
    tape = material("Yellow tape", (0.92, 0.55, 0.08), (18, 19, 22), 0.002)
    metal = material("Split pin metal", (0.81, 0.67, 0.35), (8, 8, 9), 0.002)
    floor = material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007)
    box("Cardboard base", (0, 0, base_depth / 2), d["base"], board, 0.06)
    box("Cardboard square", (cx, cy, base_depth + d["spacer"][2] / 2), d["spacer"], board, 0.03)

    rim = [(cx + x, cy + y) for x, y in _rim(d)]
    angles = [-pi / 2 + i * pi / d["teeth"] for i in range(len(rim))]
    bore = [(cx + hole * cos(a), cy + hole * sin(a)) for a in angles]
    _plate("Card wheel", rim, bore, (lift, lift + thickness), gear)

    # The start tooth is coloured with a crayon, so its patch lies just above the card.
    tip, root, back = rim[0], rim[1], rim[-1]
    slope = tuple((a + 1.2 * b) / 2.2 for a, b in zip(back, tip, strict=True))
    patch = bpy.data.meshes.new("Coloured tooth")
    patch.from_pydata([(x, y, lift + thickness + 0.004) for x, y in (tip, root, slope)], [], [(0, 1, 2)])
    colour = bpy.data.objects.new("Coloured tooth", patch)
    bpy.context.collection.objects.link(colour)
    colour.data.materials.append(coral)

    y = cy - d["contact_radius"]
    box("Standing strip", (cx + length / 2, y - thin / 2, base_depth + height / 2), (length, thin, height), coral, 0)
    foot = cx + length - foot_length / 2
    box("Folded foot", (foot, y - foot_width / 2, base_depth + thin / 2), (foot_length, foot_width, thin), coral, 0)
    box("Tape on foot", (foot, y - foot_width / 2 - 0.35, base_depth + thin), (4.2, foot_width, 0.04), tape, 0.012)
    for side in (-1, 1):
        edge = side * (base_length / 2)
        box("Tape on base edge", (edge - side * 0.4, 5, base_depth + 0.01), (1, 2, 0.04), tape, 0.012)
        box("Tape down the side", (edge + side * 0.03, 5, base_depth / 2), (0.06, 2, base_depth), tape, 0)
        box("Tape on table", (edge + side * 0.7, 5, 0.02), (1.4, 2, 0.04), tape, 0.012)
    top = lift + thickness
    smooth_cylinder("Split pin shaft", (cx, cy, top / 2), pin, top, metal, sides=16)
    smooth_cylinder("Split pin head", (cx, cy, top + 0.05), d["pin_head_diameter"] / 2, 0.09, metal, sides=48)

    box("Worktop", (0, 0, -0.5), (90, 90, 1), floor, 0)
    light((-10, -20, 30), (0, 0, 0), 5600, 12)
    light((16, 16, 20), (0, 0, 0), 1700, 14)
