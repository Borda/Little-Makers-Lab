"""Build the two-vessel siphon and show the hose arranged over the source rim.

Purpose: Give the family a view of the primed hose with a free outlet above the receiving bowl.
Scope: Read household sizes in centimetres. Build the tray, stand, matching vessels and hollow hose.
    Check the path at both inlet heights with the outlet fixed. The scene illustrates placement and
    clearance, and does not simulate priming, flow or the position where air breaks the water column.
Usage: Run make model siphon-flow or make render siphon-flow from the repository root.
Outputs: Add the parts and studio lights to Blender and report clearances and hose length.
Failure: Raise ValueError if either path clips a vessel or lacks submergence or outlet head.
Used by: The shared Blender studio for this lab's fit check and illustrated opening views.
"""

from itertools import pairwise
from math import cos, pi, sin

import bpy
from basin import molded_basin, shallow_fill
from liquids import clear_wall, liquid
from mathutils import Vector
from mathutils.geometry import interpolate_bezier
from studio import box, dimensions, light, material


def _path(source_x, floor, inlet_depth, outlet_x, outlet_z):
    """Bend the tube smoothly up from the inlet and down to the free outlet."""
    inlet_x = source_x - 4.5
    start = Vector((inlet_x, 0, floor + inlet_depth))
    crown = Vector((0, 0.9, floor + 9.2))
    stop = Vector((outlet_x, 0, outlet_z))
    left = interpolate_bezier(start, start + Vector((0, 0, 7)), crown - Vector((5.5, 0, 0)), crown, 24)
    right = interpolate_bezier(crown, crown + Vector((6, 0, 0)), stop + Vector((0, 0, 6)), stop, 24)
    return left + right[1:]


def _hose(points, outer, inner, finish):
    """Sweep a hollow, open-ended hose mesh along the checked curve."""
    segments = 20
    vertices = []
    for i, point in enumerate(points):
        tangent = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
        across = tangent.cross(Vector((0, 1, 0))).normalized()
        up = tangent.cross(across)
        for radius in (outer, inner):
            for j in range(segments):
                angle = 2 * pi * j / segments
                vertices.append(point + radius * (cos(angle) * across + sin(angle) * up))

    # Join inside and outside separately to leave the bore open at each end.
    faces = []
    for i in range(len(points) - 1):
        base = 2 * segments * i
        for j in range(segments):
            a, b = base + j, base + (j + 1) % segments
            faces.append((a, b, b + 2 * segments, a + 2 * segments))
            faces.append((a + segments, a + 3 * segments, b + 3 * segments, b + segments))
    for end in (0, len(points) - 1):
        base = end * 2 * segments
        for j in range(segments):
            a, b = base + j, base + (j + 1) % segments
            face = (a, a + segments, b + segments, b)
            faces.append(face if end else tuple(reversed(face)))

    mesh = bpy.data.meshes.new("Hollow flexible tube")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Clear siphon hose", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    for face in mesh.polygons[: 2 * segments * (len(points) - 1)]:
        face.use_smooth = True


def assemble() -> None:
    """Place both vessels and verify each starting configuration from the hose geometry."""
    d = dimensions()
    length, width = d["inside_length"], d["inside_width"]
    rim, height, base = d["rim_thickness"], d["rim_height"], d["bottom"]
    stand, depth = d["stand_height"], d["water_depth"]
    outer, inner = d["hose_outer_radius"], d["hose_inner_radius"]
    outlet_z = d["outlet_height"]
    offset = (length + 2 * rim + d["bowl_gap"]) / 2
    floor = stand + base
    level = floor + depth
    if not 0 < inner < outer or not 0 < depth < height or min(outlet_z - base - height, level - outlet_z) <= outer:
        raise ValueError("Check tube bore, water head and free outlet clearance")
    volume = length * width * height / 1000
    if volume < 1:
        raise ValueError("Use vessels of at least one litre")

    paths = []
    for inlet in d["inlet_heights"]:
        points = _path(-offset, floor, inlet, offset, outlet_z)
        walls = [offset - length / 2, -offset + length / 2]
        rim_clearance = []
        for wall, top in zip(walls, (base + height, floor + height), strict=True):
            close = [p.z - top - outer for p in points if abs(p.x - wall) < rim + 2 * outer]
            rim_clearance.append(min(close))
        bore_length = sum((b - a).length for a, b in pairwise(points))
        if min(depth - inlet, inlet, *rim_clearance) <= outer or max(abs(p.y) for p in points) + outer >= width / 2:
            raise ValueError("Keep the full hose end submerged and the bend clear of the rims")
        if not 30 <= bore_length <= 36:
            raise ValueError("The path must fit the nominal 35 cm hose")
        print(
            f"Inlet {inlet:g} cm above floor, {depth - inlet:g} cm submerged, hose path {bore_length:.2f} cm, "
            f"nearest rim clearance {min(rim_clearance):.2f} cm"
        )
        paths.append(points)
    print(f"Vessel capacity {volume:.3f} L each, outlet {level - outlet_z:g} cm below source water")

    vessel = material("Clear molded plastic", (0.79, 0.92, 0.96), (1, 1, 1), 0, 0.14)
    clear_wall(vessel)
    water = material("Water", (0.46, 0.73, 0.83), (1, 1, 1), 0, 0.065)
    liquid(water)
    hose = material("Flexible clear blue tube", (0.17, 0.68, 0.83), (7, 7, 7), 0, 0.16)
    hose.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.48
    stand_finish = material("Beech stand", (0.52, 0.25, 0.08), (0.12, 4, 9), 0.031, 0.46)
    tray_finish = material("Dark teal tray", (0.041, 0.16, 0.21), (5, 5, 5), 0, 0.19)
    counter = material("Soft sand", (0.63, 0.53, 0.37), (5, 5, 5), 0.012, 0.7)
    stand_length = length + 2 * rim + 0.7
    box("Stand", (-offset, 0, stand / 2), (stand_length, width + 2 * rim + 0.7, stand), stand_finish, 0.16)
    for x, z in ((-offset, stand), (offset, 0)):
        tub = molded_basin(length, width, base, rim, height, 0.65, vessel)
        tub.location = (x, 0, z)
    source = shallow_fill(length, width, floor, depth, 0.65, water)
    source.location.x = -offset
    pen = material("Red pen", (0.62, 0.05, 0.03), (1, 1, 1), 0, 0.5)
    for mark in range(1, round(depth) + 1):
        place = (-offset - length / 2 + 1.75, -width / 2 - rim - 0.03, floor + mark)
        box(f"Pen mark {mark} cm", place, (2.1, 0.06, 0.14), pen, 0)
    _hose(paths[0], outer, inner, hose)
    tray_x, tray_y = 2 * length + 2 * d["bowl_gap"] + 5, width + 5
    tray = molded_basin(tray_x - 0.8, tray_y - 0.8, 0.4, 0.4, 1, 1.15, tray_finish)
    tray.location.z = -0.4
    box("Counter", (0, 0, -0.9), (125, 125, 1), counter, 0)
    light((-20, -22, 38), (0, 0, 6), 14500, 25)
    light((24, 21, 29), (0, 0, 6), 11500, 23)
