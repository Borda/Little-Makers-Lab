"""Build the three cardboard gears and verify the nominal tooth mesh.

Purpose: Model the assembled workshop parts from the same cut profile used in the tracing sheet.
Scope: Dimensions are centimetres. The independent movable bases hold paper axles upright. The model
    checks clearances and discrete positions of one repeating tooth pair. It does not model deformed
    teeth, hole wear, cardboard stiffness, friction or hand-cut tolerances.
Usage: Run make model gear-direction or make lab gear-direction from the repository root.
Outputs: Populate the Blender opening scene with the complete three-gear arrangement and report measured fit.
Failure: Invalid dimensions, interference or a loose mesh stop model generation.
Used by: The shared Blender studio and the local drawing generator, which imports the planar profile.
"""

from itertools import pairwise
from math import acos, cos, isclose, pi, radians, sin, sqrt, tan


def tooth_outline(d: dict, phase: float = 0.0) -> list[tuple[float, float]]:
    """Trace matching involute flanks and blunt tooth tips from the measured pitch circle."""
    teeth = d["teeth"]
    sweep = 2 * pi / teeth
    pitch = d["pitch_radius"]
    pressure = radians(d["pressure_degrees"])
    base = pitch * cos(pressure)
    half_pitch_angle = d["pitch_tooth_width"] / (2 * pitch)
    root, tip = d["root_radius"], d["tip_radius"]
    radii = [base + (tip - base) * step / 8 for step in range(9)]
    angles = []
    for radius in radii:
        pressure_at_radius = acos(base / radius)
        angles.append(half_pitch_angle + tan(pressure) - pressure - (tan(pressure_at_radius) - pressure_at_radius))
    if not root < base < pitch < tip or not 0 < angles[-1] < angles[0] < sweep / 2:
        raise ValueError("Tooth must have positive tip width and a root gap")

    # The low radial segments are clear of the active flanks in the nominal assembly.
    one_tooth = [(root, -sweep / 2), (root, -angles[0])]
    one_tooth.extend(zip(radii, (-a for a in angles)))
    one_tooth.append((tip, 0))
    one_tooth.extend(zip(reversed(radii), reversed(angles)))
    one_tooth.append((root, angles[0]))
    return [
        (r * cos(phase + tooth * sweep + a), r * sin(phase + tooth * sweep + a))
        for tooth in range(teeth)
        for r, a in one_tooth
    ]


def _check_mesh(d):
    """Check root clearance, overlap and interference through one whole tooth period."""
    # The drawing generator uses the same profile outside Blender.
    from mathutils.geometry import intersect_line_line_2d

    pitch, gap = d["pitch_radius"], d["centre_spacing"]
    tip, root = d["tip_radius"], d["root_radius"]
    base = pitch * cos(radians(d["pressure_degrees"]))
    if not 2 * base < gap < 2 * tip:
        raise ValueError("Gear spacing falls outside the engagement interval")
    working = acos(2 * base / gap)
    overlap = (2 * sqrt(tip**2 - base**2) - gap * sin(working)) / (2 * pi * base / d["teeth"])
    root_gap = gap - tip - root
    if root_gap <= 0 or overlap <= 1:
        raise ValueError("Each engaged tooth requires root clearance and overlap with the following tooth")
    if sqrt(tip**2 - base**2) >= gap * sin(working):
        raise ValueError("The opposing tip must leave the flank before reaching its base circle")

    # Only the sectors inside the other wheel's outer radius can intersect.
    for step in range(61):
        phase = 2 * pi * step / (60 * d["teeth"])
        profiles = [tooth_outline(d, phase), tooth_outline(d, pi / d["teeth"] - phase)]
        left, right = profiles
        right = [(x + gap, y) for x, y in right]
        left_edges = [(a, b) for a, b in zip(left, left[1:] + left[:1]) if max(a[0], b[0]) >= gap - tip]
        right_edges = [(a, b) for a, b in zip(right, right[1:] + right[:1]) if min(a[0], b[0]) <= tip]
        if any(intersect_line_line_2d(a, b, c, e) for a, b in left_edges for c, e in right_edges):
            raise ValueError(f"Nominal gear outlines interfere at phase {phase:g} rad")
    print(
        f"Mesh fit: {d['teeth']} teeth each, {gap:g} cm centres, {root_gap:g} cm radial tip clearance, "
        f"{overlap:.2f} nominal flank contact ratio, 61 poses clear per tooth period"
    )


def _ring(name, outline, centre, outer_z, thickness, bore, finish):
    """Build a flat board part with a hole concentric to its cut outer boundary."""
    import bpy

    size = len(outline)
    inner = [(bore * x / sqrt(x * x + y * y), bore * y / sqrt(x * x + y * y)) for x, y in outline]
    loops = [outline, inner, inner, outline]
    heights = [outer_z - thickness, outer_z - thickness, outer_z, outer_z]
    points = [(x, y, z) for ring, z in zip(loops, heights) for x, y in ring]
    faces = []
    for layer in range(4):
        here, there = layer * size, ((layer + 1) % 4) * size
        for i in range(size):
            j = (i + 1) % size
            faces.append((here + j, here + i, there + i, there + j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    obj.location.x = centre
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def assemble() -> None:
    """Place the gear train on identical bases and measure the axle and layer fit."""
    from studio import box, dimensions, light, material

    d = dimensions()
    _check_mesh(d)
    grain = (13, 15, 36)
    clay = material("Slate clay", (0.20, 0.16, 0.30), (8, 8, 8), 0.012)
    kraft = material("Smooth brown card", (0.72, 0.48, 0.27), grain, 0.012)
    straw = material("Paper straw", (0.96, 0.87, 0.66), grain, 0.007)
    colours = [(0.015, 0.30, 0.72), (0.025, 0.45, 0.20), (0.88, 0.24, 0.035)]
    size, height, thickness = d["base_size"], d["base_height"], d["board"]
    gap, bore = d["centre_spacing"], d["bore_radius"]
    outset = height - d["axle_embed"]
    end = outset + d["axle_length"]
    supports, wheels, axles = [], [], []
    for i, x in enumerate((-gap, 0, gap)):
        box("Clay stand", (x, 0, height / 2), (size, size, height), clay, 0.23)
        r = d["axle_radius"]
        tube = [(r * cos(a * pi / 24), r * sin(a * pi / 24)) for a in range(48)]
        axles.append(_ring("Blunt paper straw axle", tube, x, end, d["axle_length"], r - 0.045, straw))
        radius = d["support_radius"]
        disk = [(radius * cos(a * pi / 16), radius * sin(a * pi / 16)) for a in range(32)]
        supports.append(_ring("Support disk", disk, x, height + thickness, thickness, bore, kraft))
        phase = (i % 2) * pi / d["teeth"]
        gear = _ring("Gear", tooth_outline(d, phase), x, height + 2 * thickness, thickness, bore, kraft)
        wheels.append(gear)
        mark = material(f"Wheel {i + 1} marker", colours[i], grain, 0.006)
        box("Colour mark", (x, -2.0, height + 2 * thickness + 0.01), (0.42, 0.82, 0.02), mark, 0.008)

    for support, wheel, axle in zip(supports, wheels, axles):
        board_top = max(v.co.z for v in wheel.data.vertices)
        axle_radius = max(v.co.xy.length for v in axle.data.vertices)
        hole_radius = min(v.co.xy.length for v in wheel.data.vertices)
        support_top = max(v.co.z for v in support.data.vertices)
        if not (
            support.location.x == wheel.location.x == axle.location.x
            and isclose(hole_radius - axle_radius, bore - d["axle_radius"], abs_tol=0.00001)
            and hole_radius > axle_radius
            and isclose(min(v.co.z for v in wheel.data.vertices), support_top, abs_tol=0.00001)
            and min(v.co.z for v in axle.data.vertices) + axle.location.z < height < board_top < end
        ):
            raise ValueError("The board must sit level and turn freely on its mounted paper axle")
    if not all(isclose(b.location.x - a.location.x, gap, abs_tol=0.00001) for a, b in pairwise(wheels)):
        raise ValueError("The same adjacent centre spacing is required in both arrangements")
    print(
        f"Mount fit: {2 * bore:g} cm holes, {2 * d['axle_radius']:g} cm axles, {end - board_top:g} cm above the wheel"
    )

    table = material("Deep blue work table", (0.10, 0.21, 0.26), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (180, 160, 2), table, 0.2)
    light((-15, -12, 24), (0, 0, 1.5), 11000, 16)
    light((17, 7, 17), (0, 0, 1.5), 4900, 12)
