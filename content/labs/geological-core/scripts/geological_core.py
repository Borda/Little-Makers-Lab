"""Build and measure a layered clay block with its paper strip and a geological core sample.

Purpose: Give the lab an editable tabletop scene that shows the covered block and the first core at the same scale.
Scope: Read centimetres from out/geometry.json. Check the three vertical bores, the layer contacts, the strip and
    the wall thickness and length of the clear tubes. The scene shows only the first bore and hides the middle layer.
Usage: Run make model geological-core or make lab geological-core from the repository root.
Outputs: Populate the shared Blender scene with the clay, strip, clear tubes, paper and lighting.
Failure: Report an invalid bore, sample or tube fit before publishing the local model.
Used by: The geological core sample lab and the default print edition.
"""

from math import hypot, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label: str, actual: float, expected: float) -> None:
    """Compare measured mesh coordinates in centimetres."""
    if not isclose(actual, expected, abs_tol=0.0001):
        raise ValueError(f"{label}: measured {actual:g} cm; expected {expected:g} cm")


def _cylinder(
    name: str,
    radius: float,
    length: float,
    location: tuple[float, float, float],
    *,
    open_ends: bool = False,
) -> bpy.types.Object:
    """Create a round part whose local Z axis runs along its length."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64,
        radius=radius,
        depth=length,
        end_fill_type="NOTHING" if open_ends else "NGON",
        location=location,
    )
    obj = bpy.context.object
    obj.name = name
    return obj


def _measure_layer(layer: bpy.types.Object, bottom: float, size: tuple[float, float, float]) -> None:
    """Check that the clay touches the adjoining part at the intended elevations."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = layer.evaluated_get(graph)
    corners = [mesh.matrix_world @ Vector(corner) for corner in mesh.bound_box]
    for axis, coordinates in enumerate(zip(*corners)):
        _check(f"{layer.name} size on axis {axis}", max(coordinates) - min(coordinates), size[axis])
        expected_minimum = bottom if axis == 2 else layer.location[axis] - size[axis] / 2
        _check(f"{layer.name} start on axis {axis}", min(coordinates), expected_minimum)


def _bore(layer: bpy.types.Object, centre: float, outer_radius: float, depth: float, thickness: float) -> None:
    """Cut one full-depth bore and measure its wall on the finished layer mesh."""
    bit = _cylinder("Bore cutter", outer_radius, depth + 1, (centre, 0, depth / 2))
    hole = layer.modifiers.new("Bore", "BOOLEAN")
    hole.operation = "DIFFERENCE"
    hole.object = bit
    bpy.context.view_layer.objects.active = layer
    layer.modifiers.move(len(layer.modifiers) - 1, 0)
    bpy.ops.object.modifier_apply(modifier=hole.name)
    bpy.data.objects.remove(bit, do_unlink=True)

    # A vertical ray through the centre must clear this layer. A horizontal ray
    # at mid-height must meet its cylindrical wall at the intended diameter.
    local_centre = centre - layer.location.x
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = layer.evaluated_get(graph)
    hit, *_ = mesh.ray_cast((local_centre, 0, thickness), (0, 0, -1))
    if hit:
        raise ValueError(f"{layer.name} blocks the bore at {centre:g} cm")
    hit, point, *_ = mesh.ray_cast((local_centre, 0, 0), (0, 1, 0))
    if not hit:
        raise ValueError(f"{layer.name} has no bore wall at {centre:g} cm")
    _check("Bore radius", point.y, outer_radius)


def _sample_tube(d: dict, centre: float, inner: float, outer: float, clear: bpy.types.Material) -> None:
    """Check a clear sampling tube and place its open end near the clay block."""
    length = d["straw_length"]
    tube = _cylinder("Clear sampling tube", outer, length, (centre, -1.9 - length / 2, outer), open_ends=True)
    wall = tube.modifiers.new("Tube wall", "SOLIDIFY")
    wall.thickness = outer - inner
    wall.offset = -1
    tube.rotation_euler.x = pi / 2
    tube.data.materials.append(clear)
    graph = bpy.context.evaluated_depsgraph_get()
    vertices = [vertex.co for vertex in tube.evaluated_get(graph).data.vertices]
    radii = [hypot(vertex.x, vertex.y) for vertex in vertices]
    _check("Tube outside radius", max(radii), outer)
    _check("Tube inside radius", min(radii), inner)
    _check("Tube length", max(v.z for v in vertices) - min(v.z for v in vertices), length)


def _measure_bores(positions: tuple[float, ...], size: tuple[float, float, float], radius: float) -> None:
    """Drill all three places in a trial block, measure them and take the block away again."""
    length, width, thickness = size
    trial = material("Trial clay", (0.5, 0.5, 0.5), (15, 15, 15), 0.012)
    for index in range(3):
        slab = box(f"Trial layer {index}", (0, 0, (index + 0.5) * thickness), (length, width, thickness), trial, 0)
        for centre in positions:
            _bore(slab, centre, radius, 3 * thickness, thickness)
        bpy.data.objects.remove(slab, do_unlink=True)


def _strip(d: dict, height: float) -> None:
    """Wrap the paper strip round the four sides and check that it hides the middle layer."""
    length, width, wall, tall = d["length"], d["width"], 0.02, d["strip_width"]
    overlap = d["strip_length"] - 2 * (length + width)
    if not (2 * d["layer"] < tall < height and 1 <= overlap < length):
        raise ValueError("The strip must hide the middle layer, stay below the top and overlap itself")
    white = material("White paper strip", (0.9, 0.88, 0.82), (20, 20, 20), 0.001)
    for side in (-1, 1):
        box("Strip long side", (0, side * (width + wall) / 2, tall / 2), (length + 2 * wall, wall, tall), white, 0)
        box("Strip short side", (side * (length + wall) / 2, 0, tall / 2), (wall, width, tall), white, 0)
    box("Strip overlap", ((overlap - length) / 2, -(width + 3 * wall) / 2, tall / 2), (overlap, wall, tall), white, 0)


def _mark(letter: str, centre: float, height: float, ink: bpy.types.Material) -> None:
    """Write the letter of a drilling place into the cap beside its dot."""
    bpy.ops.object.text_add(location=(centre - 1.05, -0.33, height + 0.004))
    sign = bpy.context.object
    sign.name = f"Mark {letter}"
    sign.data.body = letter
    sign.data.size = 0.95
    sign.data.align_x = "CENTER"
    sign.data.offset = 0.02
    sign.data.materials.append(ink)


def assemble() -> None:
    """Build the example block, then lay the first core and two empty tubes on the paper."""
    d = dimensions()
    length, width, thickness = d["length"], d["width"], d["layer"]
    inner, outer = d["straw_inner"] / 2, d["straw_outer"] / 2
    section = length / 3
    depth = 3 * thickness
    if not (0 < inner < outer < min(width, section) / 2 and depth < d["straw_length"]):
        raise ValueError("Bores must fit inside the clay and the straw must reach the paper")

    clay = {
        label: material(label, colour, (15, 15, 15), 0.012, 0.79)
        for label, colour in (
            ("Terracotta clay", (0.44, 0.105, 0.037)),
            ("Pollen clay", (0.87, 0.6, 0.07)),
            ("Fern clay", (0.016, 0.24, 0.07)),
            ("Sky clay", (0.025, 0.29, 0.59)),
        )
    }
    brown, yellow, green, blue = clay.values()
    positions = (-section, 0, section)
    _measure_bores(positions, (length, width, thickness), outer)
    ink = material("Pencil mark", (0.02, 0.04, 0.08), (15, 15, 15), 0.001)
    for name, bottom, colour in (("Base", 0.0, brown), ("Cap", 2 * thickness, blue)):
        slab = box(name, (0, 0, bottom + thickness / 2), (length, width, thickness), colour, 0.09)
        _bore(slab, positions[0], outer, depth, thickness)
        _measure_layer(slab, bottom, (length, width, thickness))
    for letter, centre in zip("ABC", positions):
        _mark(letter, centre, depth, ink)
    for centre in positions[1:]:
        dot = _cylinder("Drilling dot", 0.13, 0.01, (centre, 0, depth + 0.003))
        dot.data.materials.append(ink)
    _strip(d, depth)

    clear = bpy.data.materials.new("Clear drinking straw")
    clear.use_nodes = True
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1.0
    shader.inputs["Roughness"].default_value = 0.12

    # The brown layer was the last to enter, so it remains at the sampling tip.
    # Touching cylindrical sample faces show the colour order through the wall.
    for site, (centre, colour) in enumerate(zip(positions, (yellow, green, yellow)), start=1):
        middle = box(f"Middle {site}", (centre, 0, 1.5 * thickness), (section, width, thickness), colour, 0)
        if site == 1:
            _bore(middle, centre, outer, depth, thickness)
        _measure_layer(middle, thickness, (section, width, thickness))
        _sample_tube(d, centre, inner, outer, clear)
        if site > 1:
            continue
        for layer, tint in enumerate((brown, colour, blue)):
            y = -1.9 - (layer + 0.5) * thickness
            core = _cylinder(f"Core {site} layer {layer + 1}", inner, thickness, (centre, y, outer))
            core.rotation_euler.x = pi / 2
            core.data.materials.append(tint)
            _check("Core radius", max(hypot(v.co.x, v.co.y) for v in core.data.vertices), inner)
            bpy.context.view_layer.update()
            vertices = [core.matrix_world @ vertex.co for vertex in core.data.vertices]
            _check("Core lower face", max(vertex.y for vertex in vertices), y + thickness / 2)
            _check("Core upper face", min(vertex.y for vertex in vertices), y - thickness / 2)
            _check("Core contact with inner wall", min(vertex.z for vertex in vertices), outer - inner)

    paper = material("Off-white work paper", (0.86, 0.82, 0.75), (20, 20, 20), 0.001)
    # The rest of the A4 sheet, folded in half, reaches past the front of the picture.
    sheet = (21 - d["strip_width"], d["strip_length"] / 2)
    box("Paper", (0, 3 - sheet[0] / 2, -0.01), (sheet[1], sheet[0], 0.02), paper, 0)
    surface = material("Cool charcoal worktop", (0.09, 0.125, 0.15), (3, 3, 3), 0.006)
    box("Worktop", (0, 0, -0.52), (100, 100, 1), surface, 0.1)
    target = (0, 0, 0.8)
    light((-8, -5, 12), target, 1550, 12)
    light((7, 4, 10), target, 980, 10)
    print(
        f"Three bores: depth {depth:g} cm; diameter {2 * outer:g} cm; "
        f"spacing {section:g} cm; sample diameter {2 * inner:g} cm; tube length {d['straw_length']:g} cm"
    )
