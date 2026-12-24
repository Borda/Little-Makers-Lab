"""Check a torch path through a clear container with three measured fill levels.

Purpose: Provide a dimensioned tabletop view for the light-scattering experiment.
Scope: Read centimetres and millilitres from out/geometry.json. A nominal drop volume only checks the space required for the additions. The render shows the apparatus with clear water before the first drop and is not a measurement of visibility or light scattering.
Usage: Run make model milky-beam or make render milky-beam at the repository root.
Outputs: Link the vessel, torch, trial fills, taped paper and lighting into the Blender scene.
Failure: Reject a leaking or overflowing fill geometry, a torch that touches the vessel, paper that leaves the vessel wall or a beam position outside the water.
Used by: The shared Blender studio and the two milky beam opening views.
"""

from math import cos, isclose, pi, sin

import bpy
from geometry import mesh_extent
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _vessel(d: dict) -> bpy.types.Object:
    """Build the open clear box and return its floor."""
    width, depth = d["vessel_width"], d["vessel_depth"]
    rim, floor, wall = d["rim"], d["base"], d["wall"]
    clear = material("Clear food storage plastic", (0.90, 0.96, 0.98), (10, 10, 10), 0, 0.10)
    clear_wall(clear)
    bottom = box("Vessel floor", (0, 0, floor / 2), (width + 2 * wall, depth + 2 * wall, floor), clear, 0)
    middle, height = (rim + floor) / 2, rim - floor
    # Four straight walls leave the top open for the drops and spoon.
    for sign in (-1, 1):
        box("Vessel end", (sign * (width + wall) / 2, 0, middle), (wall, depth, height), clear, 0)
        box("Vessel side", (0, sign * (depth + wall) / 2, middle), (width + 2 * wall, wall, height), clear, 0)
    return bottom


def _barrel(name: str, start: float, end: float, radii: tuple, height: float, finish) -> bpy.types.Object:
    """Lay one turned torch part along the light path."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=96,
        radius1=radii[0],
        radius2=radii[1],
        depth=end - start,
        location=((start + end) / 2, 0, height),
        rotation=(0, pi / 2, 0),
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Rounded casing", "BEVEL")
    bevel.width = 0.08
    bevel.segments = 4
    return part


def _torch(d: dict) -> bpy.types.Object:
    """Rest the head of the torch on the table with its lens facing the vessel and return the lens."""
    radius, grip = d["torch_radius"], d["torch_grip_radius"]
    lens_x = -d["vessel_width"] / 2 - d["wall"] - d["torch_gap"]
    tail, neck = lens_x - d["torch_length"], lens_x - d["torch_head"]
    yellow = material("Yellow torch plastic", (0.85, 0.46, 0.05), (7, 7, 7), 0.002, 0.35)
    teal = material("Teal torch plastic", (0.03, 0.36, 0.32), (7, 7, 7), 0.002, 0.35)
    red = material("Red switch plastic", (0.70, 0.05, 0.03), (7, 7, 7), 0.002, 0.35)
    _barrel("Torch grip", tail, neck, (grip, grip), radius, yellow)
    _barrel("Torch neck", neck, lens_x - 1.8, (grip, radius), radius, teal)
    _barrel("Torch head", lens_x - 1.8, lens_x - 0.03, (radius, radius), radius, teal)
    box("Torch switch", (tail + 1.9, 0, radius + grip + 0.05), (1.5, 0.6, 0.24), red, 0.1)
    lit = material("Lit torch lens", (0.95, 0.86, 0.56), (8, 8, 8), 0, 0.27)
    shader = lit.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Emission Color"].default_value = (1, 0.89, 0.60, 1)
    shader.inputs["Emission Strength"].default_value = 2
    lens = _barrel("Lit torch lens", lens_x - 0.03, lens_x, (0.78 * radius, 0.78 * radius), radius, lit)
    lens.modifiers.clear()
    return lens


def _strap(d: dict, finish) -> None:
    """Hold the grip down with one strip of tape stuck to the table on both sides."""
    grip, height, half = d["torch_grip_radius"] + 0.02, d["torch_radius"], d["tape_width"] / 2
    x = -d["vessel_width"] / 2 - d["wall"] - d["torch_gap"] - 5.4
    # The tape leaves the grip steeply on each side and then lies flat on the table.
    arc = [(grip * cos(k * pi / 32), height + grip * sin(k * pi / 32)) for k in range(-2, 35)]
    line = [(4.0, 0.02), (2.2, 0.02), *arc, (-2.2, 0.02), (-4.0, 0.02)]
    points = [(x + side * half, y, z) for y, z in line for side in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(line) - 1)]
    mesh = bpy.data.meshes.new("Torch tape")
    mesh.from_pydata(points, [], faces)
    mesh.materials.append(finish)
    strap = bpy.data.objects.new("Torch tape", mesh)
    bpy.context.collection.objects.link(strap)
    strap.modifiers.new("Tape thickness", "SOLIDIFY").thickness = d["tape_thickness"]


def _paper(d: dict, tape) -> None:
    """Tape the dark paper upright against the back wall and check that it touches."""
    width, thick, height = d["paper"]
    back, side = d["vessel_depth"] / 2 + d["wall"], d["vessel_width"] / 2 + d["wall"]
    charcoal = material("Charcoal paper", (0.045, 0.060, 0.078), (6, 6, 6), 0.002)
    sheet = box("Dark paper", (0, back + thick / 2, height / 2), (width, thick, height), charcoal, 0)
    bpy.context.view_layer.update()
    front, foot = mesh_extent(sheet, 1)[0], mesh_extent(sheet, 2)[0]
    if not isclose(front, back, abs_tol=0.0001) or not isclose(foot, 0, abs_tol=0.0001) or width / 2 < side + 1.9:
        raise ValueError("The paper must stand on the table, touch the back wall and leave room for the tape")
    strip, film = d["tape_width"], d["tape_thickness"]
    for sign in (-1, 1):
        box("Tape on paper", (sign * (side + 0.95), back - film / 2, 5.1), (1.9, film, strip), tape, 0)
        box("Tape on wall", (sign * (side + film / 2), back - 0.95, 5.1), (film, 1.9, strip), tape, 0)


def _fills(d: dict, floor: float, lens_z: float) -> None:
    """Check the volume, headroom and beam cover of each trial and show the clear water only."""
    water = material("Clear water", (0.83, 0.93, 0.98), (1, 1, 1), 0, 0.10)
    liquid(water)
    # Coincident polygons black out the transmitted face in Cycles, so keep 0.02 cm between the surfaces.
    gap = 0.02
    width, depth, rim = d["vessel_width"] - 2 * gap, d["vessel_depth"] - 2 * gap, d["rim"]
    base = floor + gap
    for drops in d["milk_drops"]:
        volume = d["water_ml"] + drops * d["drop_ml_estimate"]
        height = volume / (width * depth)
        fill = box("Trial liquid", (0, 0, base + height / 2), (width, depth, height), water, 0)
        low, top = fill.location.z - fill.dimensions.z / 2, fill.location.z + fill.dimensions.z / 2
        measured = fill.dimensions.x * fill.dimensions.y * fill.dimensions.z
        if not isclose(measured, volume, abs_tol=0.0001) or not isclose(low, base, abs_tol=0.00001):
            raise ValueError("The fill volume or optical mesh clearance is incorrect")
        if not low < lens_z - d["beam_radius"] < lens_z + d["beam_radius"] < top < rim:
            raise ValueError(f"Beam leaves the liquid or fill reaches the rim at {drops} drops")
        if drops:
            fill.hide_render = True
            fill.hide_set(True)
        print(f"{drops} drops: {measured:.2f} mL, {top - low:.2f} cm fill, {rim - top:.2f} cm headroom")


def assemble() -> None:
    """Keep the vessel, torch and viewing direction fixed while checking each fill."""
    d = dimensions()
    bottom = _vessel(d)
    lens = _torch(d)
    tape = material("Yellow masking tape", (0.92, 0.62, 0.05), (6, 6, 6), 0.001)
    _strap(d, tape)
    _paper(d, tape)
    bpy.context.view_layer.update()
    face = mesh_extent(lens, 0)[1]
    gap = -d["vessel_width"] / 2 - d["wall"] - face
    if not isclose(gap, d["torch_gap"], abs_tol=0.0001):
        raise ValueError("The torch lens must remain clear of the vessel exterior")
    print(f"Torch gap {gap:.2f} cm, light axis {lens.location.z:.2f} cm above the table")
    _fills(d, bottom.location.z + bottom.dimensions.z / 2, lens.location.z)

    desk = material("Light wooden desk", (0.62, 0.46, 0.31), (10, 6, 12), 0.010)
    box("Desk", (0, 0, -0.5), (95, 78, 1), desk, 0)
    for position, power, size in [((-8, -9, 20), 3000, 14), ((7, 5, 16), 2000, 12), ((-1, -8, 13), 900, 7)]:
        light(position, (0, 0, 2.5), power, size)
