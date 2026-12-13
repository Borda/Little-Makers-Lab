"""Shade liquids and thin vessel walls in the illustrated workshop scenes.

Purpose: Show a legible waterline, reflections and submerged parts without solid paint.
Scope: Change surface optics only. The lab owns the fill geometry, level and measured volume.
Usage: Call the matching function on the material in the Blender model.
Outputs: Replace the workbench grain with an optical surface in Cycles.
Failure: Blender node errors propagate to the render command.
Used by: Liquid experiments in the illustrated edition.
"""

import bpy


def _optics(finish, tint, index, roughness, transmission, ripple, passthrough):
    """Keep shadows permeable to daylight even with several nested refracting surfaces."""
    tree = finish.node_tree
    nodes = tree.nodes
    nodes.clear()
    link = tree.links.new
    shader = nodes.new("ShaderNodeBsdfPrincipled")
    shader.inputs["Base Color"].default_value = (*tint, 1)
    shader.inputs["IOR"].default_value = index
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Transmission Weight"].default_value = transmission
    if ripple:
        # Disturb the reflection only on upward-facing surfaces, never the vessel walls.
        geometry = nodes.new("ShaderNodeNewGeometry")
        wave = nodes.new("ShaderNodeTexNoise")
        wave.inputs["Scale"].default_value = 0.62
        wave.inputs["Detail"].default_value = 1.6
        link(geometry.outputs["Position"], wave.inputs["Vector"])
        normal = nodes.new("ShaderNodeSeparateXYZ")
        link(geometry.outputs["Normal"], normal.inputs[0])
        bump = nodes.new("ShaderNodeBump")
        bump.inputs["Distance"].default_value = ripple
        link(normal.outputs["Z"], bump.inputs["Strength"])
        link(wave.outputs["Fac"], bump.inputs["Height"])
        link(bump.outputs[0], shader.inputs["Normal"])

    # Straight-through rays on very thin clear walls avoid double images of measuring marks.
    ray = nodes.new("ShaderNodeLightPath")
    weight = nodes.new("ShaderNodeMath")
    weight.operation = "MAXIMUM"
    weight.inputs[1].default_value = passthrough
    link(ray.outputs["Is Shadow Ray"], weight.inputs[0])
    mix = nodes.new("ShaderNodeMixShader")
    link(weight.outputs[0], mix.inputs[0])
    link(shader.outputs[0], mix.inputs[1])
    link(nodes.new("ShaderNodeBsdfTransparent").outputs[0], mix.inputs[2])
    link(mix.outputs[0], nodes.new("ShaderNodeOutputMaterial").inputs["Surface"])
    scene = bpy.context.scene
    scene.cycles.transparent_max_bounces = 16
    scene.cycles.transmission_bounces = 12


def clear_wall(finish):
    """Keep a clear plastic or glass rim visible against a bright work surface."""
    _optics(finish, (0.96, 0.985, 1.0), 1.47, 0.055, 1.0, 0, 0.34)


def liquid(finish, tint=(0.79, 0.948, 0.99), *, ripple=0.005, index=1.333, transmission=0.98):
    """Give standing water a smooth surface and moving water a stronger reflected ripple."""
    _optics(finish, tint, index, 0.045, transmission, ripple, 0)
