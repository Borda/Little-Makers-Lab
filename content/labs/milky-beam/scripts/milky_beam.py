"""Check a torch path through a clear container with three measured fill levels.

Purpose: Provide a dimensioned tabletop view for the light-scattering experiment.
Scope: Read centimetres and millilitres from out/geometry.json. A nominal drop volume only checks the space required for the additions. The render shows the apparatus with a translucent fill and is not a measurement of visibility or light scattering.
Usage: Run make model milky-beam or make render milky-beam at the repository root.
Outputs: Link the vessel, torch, trial fills, dark card and lighting into the Blender scene.
Failure: Reject a leaking or overflowing fill geometry, a torch that touches the vessel or a beam position outside the water.
Used by: The shared Blender studio and the two milky beam opening views.
"""

from math import isclose, pi, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Keep the vessel, torch and viewing direction fixed while checking each fill."""
    d = dimensions()
    width, depth = d["vessel_width"], d["vessel_depth"]
    rim, floor, wall = d["rim"], d["base"], d["wall"]
    clear = material("Clear food storage plastic", (0.90, 0.96, 0.98), (10, 10, 10), 0.01, 0.15)
    liquid = material("Dilute milk and water", (0.83, 0.93, 0.98), (1, 1, 1), 0, 0.10)
    for finish, index, transmission in ((clear, 1.45, 1.0), (liquid, 1.33, 0.68)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index
    nodes = liquid.node_tree.nodes
    scatter = nodes.new("ShaderNodeVolumeScatter")
    scatter.inputs["Color"].default_value = (0.87, 0.94, 1, 1)
    scatter.inputs["Density"].default_value = 0.085
    liquid.node_tree.links.new(scatter.outputs["Volume"], nodes.get("Material Output").inputs["Volume"])
    glass_bottom = box("Vessel floor", (0, 0, floor / 2), (width + 2 * wall, depth + 2 * wall, floor), clear, 0)
    # Four straight walls leave the top open for the drops and spoon.
    for sign in (-1, 1):
        box("Vessel end", (sign * (width + wall) / 2, 0, (rim + floor) / 2), (wall, depth, rim - floor), clear, 0)
        box(
            "Vessel side",
            (0, sign * (depth + wall) / 2, (rim + floor) / 2),
            (width + 2 * wall, wall, rim - floor),
            clear,
            0,
        )

    torch_radius = d["torch_radius"]
    dark = material("Slate blue torch housing", (0.025, 0.068, 0.10), (6, 6, 6), 0.008, 0.42)
    yellow = material("Ochre torch trim", (0.85, 0.46, 0.05), (7, 7, 7), 0.013, 0.45)
    lens_x = -width / 2 - wall - d["torch_gap"]
    length = d["torch_length"]
    lens_thickness = 0.025
    body_end = lens_x - lens_thickness
    bpy.ops.mesh.primitive_cylinder_add(
        radius=torch_radius, depth=length, location=(body_end - length / 2, 0, torch_radius), rotation=(0, pi / 2, 0)
    )
    torch = bpy.context.object
    torch.name = "Battery torch aimed through water"
    torch.data.materials.append(dark)
    bevel = torch.modifiers.new("Rounded casing", "BEVEL")
    bevel.width = 0.13
    bevel.segments = 4
    bpy.ops.mesh.primitive_cylinder_add(
        radius=torch_radius - 0.02, depth=0.38, location=(body_end - 0.19, 0, torch_radius), rotation=(0, pi / 2, 0)
    )
    bpy.context.object.name = "Torch rim"
    bpy.context.object.data.materials.append(yellow)
    lens_finish = material("Lit torch lens", (0.95, 0.86, 0.56), (8, 8, 8), 0, 0.27)
    lens_shader = lens_finish.node_tree.nodes.get("Principled BSDF")
    lens_shader.inputs["Emission Color"].default_value = (1, 0.89, 0.60, 1)
    lens_shader.inputs["Emission Strength"].default_value = 2
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.78 * torch_radius,
        depth=lens_thickness,
        location=(lens_x - lens_thickness / 2, 0, torch_radius),
        rotation=(0, pi / 2, 0),
    )
    lens_mesh = bpy.context.object
    lens_mesh.name = "Lit torch lens"
    lens_mesh.data.materials.append(lens_finish)
    bpy.context.view_layer.update()
    lens = lens_mesh.matrix_world @ Vector((0, 0, max(v.co.z for v in lens_mesh.data.vertices)))
    if not isclose(-width / 2 - wall - lens.x, d["torch_gap"], abs_tol=0.00001):
        raise ValueError("The torch lens must remain clear of the vessel exterior")

    # The nominal light axis and cross-section must fit under the lowest fill surface.
    # Coincident glass and liquid polygons black out the transmitted face in Cycles.
    # Separate the surfaces by 0.02 cm and preserve the specified volume in each mesh.
    surface_clearance = 0.02
    fill_width = width - 2 * surface_clearance
    fill_depth = depth - 2 * surface_clearance
    vessel_floor = glass_bottom.location.z + glass_bottom.dimensions.z / 2
    fill_base = vessel_floor + surface_clearance
    for drops in d["milk_drops"]:
        volume = d["water_ml"] + drops * d["drop_ml_estimate"]
        fill_height = volume / (fill_width * fill_depth)
        fill = box(
            "Trial liquid", (0, 0, fill_base + fill_height / 2), (fill_width, fill_depth, fill_height), liquid, 0
        )
        minimum = fill.location.z - fill.dimensions.z / 2
        maximum = fill.location.z + fill.dimensions.z / 2
        measured = fill.dimensions.x * fill.dimensions.y * fill.dimensions.z
        if not isclose(measured, volume, abs_tol=0.0001) or not isclose(minimum, fill_base, abs_tol=0.00001):
            raise ValueError("The fill volume or optical mesh clearance is incorrect")
        if not minimum < lens.z - d["beam_radius"] < lens.z + d["beam_radius"] < maximum < rim:
            raise ValueError(f"Beam leaves the liquid or fill reaches the rim at {drops} drops")
        if drops != d["milk_drops"][1]:
            fill.hide_render = True
            fill.hide_set(True)
        print(f"{drops} drops: {measured:.2f} mL, {maximum - minimum:.2f} cm fill, {rim - maximum:.2f} cm headroom")

    # Illuminate the medium through the container for a representative view of the arrangement.
    bpy.ops.object.light_add(type="SPOT", location=(lens.x + 0.04, 0, lens.z))
    lamp = bpy.context.object
    lamp.name = "Illustrative torch light"
    lamp.rotation_euler = Vector((1, 0, 0)).to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = 170
    lamp.data.spot_size = radians(10)
    lamp.data.spot_blend = 0.45
    lamp.data.shadow_soft_size = 0.2

    card = material("Charcoal background card", (0.065, 0.083, 0.102), (6, 6, 6), 0.01)
    desk = material("Warm clay-coloured desk", (0.46, 0.33, 0.24), (10, 6, 12), 0.010)
    box("Dark background card", (0, 5.3, 6), (15, 0.18, 12), card, 0.03)
    box("Desk", (0, 0, -0.5), (95, 78, 1), desk, 0)
    for position, power, size in [((-8, -9, 20), 3400, 14), ((7, 5, 16), 2500, 12), ((-1, -8, 13), 1100, 7)]:
        light(position, (0, 0, 2.5), power, size)
