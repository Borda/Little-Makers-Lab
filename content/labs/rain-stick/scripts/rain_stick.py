"""Build the sealed cardboard rainstick and measure its interior.

Purpose: Let the illustrator inspect the foil, rice, end caps and tube at the scale of the physical activity.
Scope: Read centimetres from out/geometry.json. The loose rice dose is represented by a small sample of grains
    and a bulk-volume clearance check. The model checks tilt positions without simulating motion or sound.
Usage: Run make model rain-stick or make render rain-stick from the repository root.
Outputs: Add the tube, foil coil, grain sample, card caps with folded tabs, tape and table lights. Report axial and radial clearances.
Failure: Raise ValueError if the foil or grains cannot fit, a cap or its tabs are too small, the tape leaves a tab open or the three trials cannot be staged.
Used by: tools/studio.py for standalone and publication opening views of the rainstick.
"""

from itertools import product
from math import atan2, cos, degrees, isclose, pi, radians, sin, tau

import bmesh
import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

#: Shortest tab that the tape can hold along the tube.
MIN_TAB = 2.0


def _sleeve(name, start, end, inner, outer, height, finish):
    """Make an open, round sleeve lying along the tube axis."""
    count = 80
    profile = [(start, inner), (start, outer), (end, outer), (end, inner)]
    vertices = [
        (x, radius * cos(tau * i / count), height + radius * sin(tau * i / count))
        for x, radius in profile
        for i in range(count)
    ]
    faces = []
    for ring in range(len(profile)):
        current = ring * count
        following = (ring + 1) % len(profile) * count
        for i in range(count):
            next_index = (i + 1) % count
            faces.append((current + i, following + i, following + next_index, current + next_index))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.x) < 0.01
    sleeve = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sleeve)
    return sleeve


def _spiral(d, height, finish):
    """Shape the long foil rope, resting on the lower wall, with checked room for both end caps."""
    height -= d["outer_radius"] - d["wall"] - d["coil_radius"] - d["coil_wire_radius"] - 0.01
    turn_extent = d["length"] / 2 - d["coil_wire_radius"]
    radius, turns = d["coil_radius"], d["coil_turns"]
    curve = bpy.data.curves.new("Coiled foil", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["coil_wire_radius"]
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    strand = curve.splines.new("POLY")
    strand.points.add(280)
    for index, point in enumerate(strand.points):
        position = index / 280
        angle = tau * turns * position
        point.co = (turn_extent * (2 * position - 1), radius * cos(angle), height + radius * sin(angle), 1)
    foil = bpy.data.objects.new("Foil spiral", curve)
    bpy.context.collection.objects.link(foil)
    foil.data.materials.append(finish)
    return foil, strand.calc_length()


def _grain_sample(d, height, finish):
    """Place a small group of life-size grain shapes beside the marked cap."""
    mesh = bpy.data.meshes.new("Rice sample")
    seeds = bmesh.new()
    grain_scale = Matrix.Diagonal(Vector((*d["grain"], 1)))
    for offset, y in product((0.55, 1.34, 2.13), (-0.6, -0.2, 0.2, 0.6)):
        position = Matrix.Translation(Vector((-d["length"] / 2 + offset, y, height - 1.40)))
        bmesh.ops.create_uvsphere(seeds, u_segments=8, v_segments=6, radius=0.5, matrix=position @ grain_scale)
    seeds.to_mesh(mesh)
    seeds.free()
    sample = bpy.data.objects.new("Rice against the marked cap", mesh)
    bpy.context.collection.objects.link(sample)
    sample.data.materials.append(finish)
    return sample


def _tab_lengths(d: dict) -> tuple[float, float]:
    """Return the shortest and longest reach of the folded tabs along the tube.

    The square loses its corners and becomes an octagon. A tab is shortest in the middle of its side and longest
    at the slits, which start in the corners of the octagon.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        The tab length at the middle of a side and at a slit.

    Examples:
        >>> [round(value, 2) for value in _tab_lengths({"cap_square": 9, "cap_tabs": 8, "outer_radius": 2.2})]
        [2.3, 2.67]
    """
    half = d["cap_square"] / 2
    return half - d["outer_radius"], half / cos(pi / d["cap_tabs"]) - d["outer_radius"]


def _check_caps(d: dict) -> None:
    """Check that the tabs are long enough and that the tape closes every slit.

    Args:
        d: Lab dimensions in centimetres.

    Raises:
        ValueError: If a tab is too short, a slit stays open below the tape or two turns of tape cannot cover it.

    Examples:
        >>> _check_caps(dimensions())  # doctest: +SKIP
    """
    short, long = _tab_lengths(d)
    tape = d["cap_tape"]
    if short < MIN_TAB:
        raise ValueError("The cap needs longer tabs")
    if not long <= tape["covered"] <= 2 * tape["width"]:
        raise ValueError("Two turns of tape must cover every slit")
    print(
        f"Card cap: {d['cap_tabs']} tabs, {short:.2f} to {long:.2f} cm along the tube, tape covers {tape['covered']:.2f} cm"
    )


def _measure(d, tube, caps, foil, foil_length, sample, height):
    """Measure cap contact and space for the coil and rice in the rigid assembly."""
    length, outer = d["length"], d["outer_radius"]
    tube_end = max(vertex.co.x for vertex in tube.data.vertices)
    tube_inner = min(Vector((vertex.co.y, vertex.co.z - height)).length for vertex in tube.data.vertices)
    graph = bpy.context.evaluated_depsgraph_get()
    foil_shape = foil.evaluated_get(graph)
    coil_mesh = foil_shape.to_mesh()
    coil_reach = max(Vector((vertex.co.y, vertex.co.z - height)).length for vertex in coil_mesh.vertices)
    coil_end = max(abs(vertex.co.x) for vertex in coil_mesh.vertices)
    foil_shape.to_mesh_clear()
    sample_reach = max(Vector((vertex.co.y, vertex.co.z - height)).length for vertex in sample.data.vertices)
    sample_end = max(abs(vertex.co.x) for vertex in sample.data.vertices)
    for cap in caps:
        vertices = [cap.matrix_world @ vertex.co for vertex in cap.data.vertices]
        contact = min(abs(vertex.x) for vertex in vertices)
        cap_radius = max(Vector((vertex.y, vertex.z - height)).length for vertex in vertices)
        if not isclose(contact, tube_end, abs_tol=0.00001) or cap_radius < outer:
            raise ValueError("Both card caps must meet and cover the cardboard ends")
    if max(coil_reach, sample_reach) > tube_inner or max(coil_end, sample_end) > tube_end + 0.00001:
        raise ValueError("The foil coil and sample grains must stay inside the sealed tube")
    if not isclose(2 * (d["coil_radius"] - d["coil_wire_radius"]), d["marker_diameter"], abs_tol=0.01):
        raise ValueError("The coil must keep the width of the marker it was wound on")
    if foil_length > d["foil_sheet_length"]:
        raise ValueError("The foil is too short for its coil")
    _check_caps(d)
    capacity = pi * (tube_inner**2 * length - d["coil_wire_radius"] ** 2 * foil_length)
    if capacity <= d["rice_ml"]:
        raise ValueError("The loose rice must fit with room to travel")

    # Rotating the complete tube leaves internal clearance unchanged, but raises the marked end.
    span = Vector((-2 * tube_end, 0, 0))
    for angle in d["tilts"]:
        lifted = Matrix.Rotation(radians(angle), 3, "Y") @ span
        measured = degrees(atan2(lifted.z, abs(lifted.x)))
        if not isclose(measured, angle, abs_tol=0.00001) or lifted.z <= 0:
            raise ValueError(f"Tilt measure disagrees with {angle:g}°")
        print(f"Tilt {angle:g}°: marked end {lifted.z:.2f} cm above the other end")
    print(
        f"Rainstick fit: {foil_length:.2f} cm coil, {tube_inner - coil_reach:.2f} cm wall clearance, {capacity:.1f} mL chamber after coil"
    )


def assemble() -> None:
    """Stage the sealed model on a matte tabletop and illuminate both card ends."""
    d = dimensions()
    half, radius = d["length"] / 2, d["outer_radius"]
    height = radius + 0.15
    kraft = material("Spiral-wound kraft board", (0.50, 0.29, 0.12), (7, 11, 8), 0.035)
    tape = material("Yellow paper tape", (0.93, 0.60, 0.05), (22, 22, 22), 0.006)
    grain = material("Dry white rice", (0.92, 0.81, 0.59), (15, 15, 15), 0.01)
    card = material("Grey side of cereal-box card", (0.30, 0.20, 0.13), (14, 14, 14), 0.01)
    ink = material("Teal marker ink", (0.005, 0.10, 0.09), (10, 10, 10), 0.001)
    metal = material("Scrunched aluminium foil", (0.71, 0.74, 0.80), (4.1, 4.1, 4.1), 0.075, 0.32)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.85
    tube = _sleeve("Cardboard tube", -half, half, radius - d["wall"], radius, height, kraft)
    caps = []
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=80,
            radius=radius + d["cap_card"],
            depth=d["cap_card"],
            rotation=(0, pi / 2, 0),
            location=(side * (half + d["cap_card"] / 2), 0, height),
        )
        cap = bpy.context.object
        cap.name = "Card end cap"
        cap.data.materials.append(card)
        caps.append(cap)
        # Neighbouring tabs overlap, so the folded card is two layers thick.
        folded, wrap = radius + 2 * d["cap_card"], d["cap_tape"]
        start, end = sorted((side * (half + d["cap_card"]), side * (half - _tab_lengths(d)[0])))
        _sleeve("Folded tabs", start, end, radius, folded, height, card)
        start, end = sorted((side * (half + d["cap_card"]), side * (half - wrap["covered"])))
        _sleeve("Sealing tape", start, end, folded, folded + 2 * wrap["thickness"], height, tape)
        for across, up in ((wrap["width"], 2 * radius), (2 * radius, wrap["width"])):
            face = side * (half + d["cap_card"] + wrap["thickness"] / 2)
            box("Tape cross", (face, 0, height), (wrap["thickness"], across, up), tape, 0.004)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=0.75,
        depth=0.02,
        rotation=(radians(62), 0, 0),
        location=(-half + 5, -(radius + 0.004) * sin(radians(62)), height + (radius + 0.004) * cos(radians(62))),
    )
    dot = bpy.context.object
    dot.name = "Marker dot beside the first cap"
    dot.data.materials.append(ink)
    foil, foil_length = _spiral(d, height, metal)
    sample = _grain_sample(d, height, grain)
    bpy.context.view_layer.update()
    _measure(d, tube, caps, foil, foil_length, sample, height)

    surface = material("Pale blue tabletop", (0.39, 0.61, 0.72), (8, 8, 8), 0.016)
    box("Table", (0, 0, -1), (250, 140, 2), surface, 0.2)
    light((-20, -17, 26), (0, 0, 2), 14500, 25)
    light((17, 9, 24), (0, 0, 2), 12500, 20)
