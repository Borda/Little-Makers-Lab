"""Build the finished bottle rain gauge and verify the dose marks, the funnel and the stick.

Purpose: Show the gauge as it stands outdoors: covered scale, water at zero, the top turned into a funnel, a stick.
Scope: Read centimetres and millilitres from out/geometry.json. The bottle has a simplified tapered foot and a
    constant cylindrical cross section above it. The scene shows no dose mark, so it hides the result.
Usage: Run make model rain-gauge or make render rain-gauge from the repository root.
Outputs: Add the gauge, the stick and a lawn to the shared studio and print the scale spacings and clearances.
Failure: Raise ValueError if the foot, the rim tape or the funnel encroaches on a dose interval, if the funnel does
    not rest on the rim or if the stick stands above the funnel.
Used by: The shared Blender studio for model checks and illustrated editions of the rain gauge.
"""

from itertools import pairwise
from math import atan2, cos, pi, sin, sqrt, tau
from random import Random

import bpy
from studio import box, dimensions, material

_SEGMENTS = 96


def _vessel(name, profile, finish, *, ring=False):
    """Revolve the profile with a closed ring seam or two end caps."""
    n = _SEGMENTS
    vertices = [(r * cos(i * tau / n), r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    faces = [] if ring else [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) if ring else len(vertices) - n, n):
        next_ring = (start + n) % len(vertices)
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, next_ring + (i + 1) % n, next_ring + i))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _area(ring):
    """Measure the opening inside one ring of vertices."""
    return sum(a.co.cross(b.co).z for a, b in zip(ring, ring[1:] + ring[:1])) / 2


def _clear(name, tint, alpha):
    """Make a glossy see-through finish."""
    finish = material(name, tint, (1, 1, 1), 0, 0.16)
    finish.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = alpha
    return finish


def _shoulder(d, steps=16):
    """List radius and height of the outer shoulder from the neck up to the straight part."""
    r, neck = d["diameter"] / 2, d["neck_radius"]
    return [(neck + (r - neck) * (1 - cos(pi * i / steps)) / 2, d["shoulder"] * i / steps) for i in range(steps + 1)]


def _funnel(d, clear, tape):
    """Rest the shoulder of the cut-off top on the taped rim and return its lowest point and its opening."""
    wall, h = d["wall"], d["height"]
    hole = d["diameter"] / 2 - wall - 0.03
    curve = _shoulder(d)
    # The rim meets the shoulder where the shoulder is exactly as wide as the taped opening.
    touch = next(z0 + (z1 - z0) * (hole - r0) / (r1 - r0) for (r0, z0), (r1, z1) in pairwise(curve) if r0 <= hole <= r1)
    base = h + 0.03 - touch
    tip, top = base - d["neck"], base + d["shoulder"] + d["collar"]
    outer = [(d["neck_radius"], tip), *((r, base + z) for r, z in curve), (d["diameter"] / 2, top)]
    inner = [(r - wall, z) for r, z in reversed(outer)]
    part = _vessel("Upturned top", outer + inner, clear, ring=True)
    n = _SEGMENTS
    ring = part.data.vertices[len(outer) * n : (len(outer) + 1) * n]
    r = d["diameter"] / 2
    _vessel(
        "Covered upper rim",
        [(r + 0.04, top - 1.6), (r + 0.04, top + 0.03), (r - wall - 0.03, top + 0.03), (r - wall - 0.03, top - 1.6)],
        tape,
        ring=True,
    )
    for angle in (-2.3, -0.85):
        joint = box("Joint tape", ((r + 0.09) * cos(angle), (r + 0.09) * sin(angle), h + 0.1), (0.05, 1.2, 3), tape, 0)
        joint.rotation_euler.z = angle
    return tip, top, _area(ring)


def _stick(d, top):
    """Stand the stick beside the gauge and tie both together above the scale."""
    r, thick = d["diameter"] / 2 + 0.06, d["stick_radius"]
    x = r + thick + 0.08
    above = d["stick_length"] - d["stick_depth"]
    if above >= top - 1:
        raise ValueError("The stick must end at least 1 cm below the opening of the funnel")
    wood = material("Peeled stick", (0.42, 0.24, 0.1), (3, 3, 0.4), 0.05)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=thick, depth=d["stick_length"], location=(x, 0, above - d["stick_length"] / 2)
    )
    stick = bpy.context.object
    stick.name = "Stick"
    stick.data.materials.append(wood)
    cord = material("Red cord", (0.5, 0.05, 0.035), (4, 4, 4), 0.02)
    bend = atan2(sqrt(x**2 - (r - thick) ** 2), r - thick)
    for z in d["cords"]:
        if not d["cover"][1] < z < above:
            raise ValueError("Tie the cords above the scale and below the end of the stick")
        curve = bpy.data.curves.new("Cord", "CURVE")
        curve.dimensions, curve.bevel_depth = "3D", 0.13
        line = curve.splines.new("POLY")
        wide = [
            ((r + 0.13) * cos(bend + (tau - 2 * bend) * i / 60), (r + 0.13) * sin(bend + (tau - 2 * bend) * i / 60))
            for i in range(61)
        ]
        near = [
            (x + (thick + 0.13) * cos(-bend + 2 * bend * i / 20), (thick + 0.13) * sin(-bend + 2 * bend * i / 20))
            for i in range(21)
        ]
        points = wide + near
        line.points.add(len(points) - 1)
        for point, (px, py) in zip(line.points, points):
            point.co = (px, py, z, 1)
        line.use_cyclic_u = True
        loop = bpy.data.objects.new("Cord", curve)
        bpy.context.collection.objects.link(loop)
        curve.materials.append(cord)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x, -thick - 0.2, z))
        bpy.context.object.name = "Knot"
        bpy.context.object.data.materials.append(cord)
    print(f"Stick {above:g} cm above the ground, {top - above:.2f} cm below the opening")


def _lawn():
    """Set the gauge on short grass that leaves the bottle in full view."""
    rng = Random(3)
    turf = material("Lawn soil", (0.1, 0.2, 0.035), (2, 2, 2), 0.08)
    box("Lawn", (0, 30, -1), (260, 220, 2), turf, 0)
    vertices, faces = [], []
    for _ in range(26000):
        x, y = rng.uniform(-60, 60), rng.uniform(-28, 95)
        if x * x + y * y < 5.4**2:
            continue
        a, high = rng.uniform(0, tau), rng.uniform(0.7, 1.7)
        side, lean = (0.09 * cos(a), 0.09 * sin(a)), (rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5))
        n = len(vertices)
        vertices += [(x - side[0], y - side[1], 0), (x + side[0], y + side[1], 0), (x + lean[0], y + lean[1], high)]
        faces.append((n, n + 1, n + 2))
    mesh = bpy.data.meshes.new("Grass")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    grass = bpy.data.objects.new("Grass", mesh)
    bpy.context.collection.objects.link(grass)
    for colour in ((0.16, 0.36, 0.05), (0.22, 0.43, 0.07), (0.12, 0.29, 0.05)):
        mesh.materials.append(material("Grass blade", colour, (3, 5, 5), 0.006))
    mesh.polygons.foreach_set("material_index", [rng.randrange(3) for _ in faces])
    bpy.ops.object.light_add(type="SUN", location=(-40, -60, 70))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy, sun.data.angle = 3, 0.3


def _lower(d, clear, tape):
    """Build the cut bottle with its scale and water, and return the height of the last dose."""
    r, h, wall = d["diameter"] / 2, d["height"], d["wall"]
    foot, zero, bore = d["foot_height"], d["zero"], d["diameter"] / 2 - d["wall"]
    gauge = _vessel(
        "Cut PET bottle",
        [(0.8 * r, 0), (r, foot), (r, h), (bore, h), (bore, foot), (0.8 * r - wall, wall)],
        clear,
    )
    # Derive the dose rise from the modeled opening, including the faceted wall.
    area = _area(gauge.data.vertices[3 * _SEGMENTS : 4 * _SEGMENTS])
    rise = d["dose_ml"] / area
    last = zero + d["doses"] * rise
    low, high = d["strip_bottom"], d["strip_bottom"] + d["strip_length"]
    if max(last, high, d["cover"][1]) >= h - d["rim_tape"]:
        raise ValueError("The third dose, the strip and its cover must stay below the rim tape")
    if not (low < zero < last < high and d["cover"][0] < low and high < d["cover"][1]):
        raise ValueError("Every mark must fit on the strip and the strip under its cover")
    if d["cover_width"] - d["strip_width"] < 2:
        raise ValueError("The cover must hold on the bottle at least 1 cm on each side of the strip")
    _vessel(
        "Covered cut rim",
        [
            (r + 0.04, h - d["rim_tape"]),
            (r + 0.04, h + 0.03),
            (bore - 0.03, h + 0.03),
            (bore - 0.03, h - d["rim_tape"]),
        ],
        tape,
        ring=True,
    )
    amber = material("Paper tape", (0.95, 0.64, 0.12), (9, 9, 9), 0.005)
    ink = material("Marker", (0.021, 0.025, 0.028), (1, 1, 1), 0)
    box("Scale tape", (0, -r, (low + high) / 2), (d["strip_width"], 0.115, d["strip_length"]), amber, 0.035)
    mark = box("Zero mark", (0, -r - 0.067, zero), (0.8 * d["strip_width"], 0.033, 0.12), ink, 0.009)
    # The clear cover follows the round side, so only its part next to the strip is drawn flat.
    half = d["cover_width"] / d["diameter"]
    cover = [(-pi / 2 - half + 2 * half * i / 12) for i in range(13)]
    points = [((r + 0.12) * cos(a), (r + 0.12) * sin(a), z) for z in d["cover"] for a in cover]
    mesh = bpy.data.meshes.new("Clear cover")
    mesh.from_pydata(points, [], [(i, i + 1, i + 14, i + 13) for i in range(12)])
    mesh.materials.append(tape)
    bpy.context.collection.objects.link(bpy.data.objects.new("Clear cover", mesh))
    blue = material("Water in bottle", (0.072, 0.42, 0.65), (1, 1, 1), 0, 0.18)
    water = _vessel("Water at zero", [(0.8 * r - wall - 0.01, wall), (bore - 0.01, foot), (bore - 0.01, zero)], blue)
    if abs(max(vertex.co.z for vertex in water.data.vertices) - mark.location.z) > 0.001:
        raise ValueError("The water surface must align with the zero mark")
    print(f"Dose rise {10 * rise:.2f} mm × 3, cylindrical area {area:.2f} cm², rim clearance {h - last:.2f} cm.")
    return last, area


def assemble() -> None:
    """Check the three equal dose intervals, then frame the finished gauge at zero on a lawn."""
    d = dimensions()
    r, wall = d["diameter"] / 2, d["wall"]
    if not 0 < wall < d["foot_height"] < d["zero"] < d["height"] or r <= wall or d["doses"] != 3 or d["dose_ml"] <= 0:
        raise ValueError("Provide a straight section above zero and three positive dose intervals")
    clear = _clear("Clear PET", (0.50, 0.80, 0.94), 0.24)
    tape = _clear("Clear tape", (0.86, 0.94, 0.98), 0.3)
    tinted = _clear("Clear PET funnel", (0.3, 0.62, 0.85), 0.45)
    last, area = _lower(d, clear, tape)
    tip, top, opening = _funnel(d, tinted, tape)
    if tip <= last:
        raise ValueError(f"The neck ends at {tip:.2f} cm and must stay above the third dose at {last:.2f} cm")
    if abs(opening / area - 1) > 0.01:
        raise ValueError("The funnel must catch rain on the same area as the scale measures")
    print(
        f"Neck ends {tip - last:.2f} cm above the third dose, room for {10 * (tip - d['zero']):.0f} mm of rain below it"
    )
    print(f"Gauge {top:.2f} cm tall, funnel opening / measuring area {opening / area:.3f}")
    # Standing free: weight times half the foot against the push of wind on the side.
    mass = area * d["zero"] * 0.001 + 0.045
    side, force = d["diameter"] * top / 1e4, mass * 9.81 * 0.8 * r / 100
    print(f"Without the stick the wind would tip it at about {sqrt(force / (0.6 * side * top / 200)):.0f} m/s")
    _stick(d, top)
    _lawn()
