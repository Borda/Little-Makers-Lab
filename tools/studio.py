"""Provide a shared tabletop studio for the workshop models.

Purpose: Give every lab a consistent physical scale, lighting baseline and local render output.
Scope: Blender runs this module in an isolated copy of the lab. A selected model supplies the parts and fit checks.
    YAML controls camera framing. Dimensions come from the same prepared geometry used to generate the print illustrations. One
    scene unit is one centimetre.
Usage: Use make model or make render followed by the lab name at the repository root.
Outputs: Write out/model.blend and, with --render, out/lab.png. Add --preview for out/preview.png. The saved scene resolves its
    image path relative to the model so that it can be moved.
Failure: Propagate geometry, setup and rendering errors to the build command.
Used by: tools/build.py, lab models in content/labs/<slug>/scripts/ and chapter compositions in tools/scenes/.
    Requires Blender's bundled Python.
"""

import json
import os
import runpy
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def material(name: str, color: tuple, grain: tuple, relief: float, roughness: float = 0.67) -> bpy.types.Material:
    """Use centimetre coordinates to keep grain consistent across separate pieces."""
    material = bpy.data.materials.new(name)
    if material.node_tree is None:
        material.use_nodes = True
    tree = material.node_tree
    shader = tree.nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value = roughness
    coords = tree.nodes.new("ShaderNodeTexCoord")
    scale = tree.nodes.new("ShaderNodeVectorMath")
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = grain
    noise = tree.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1
    noise.inputs["Detail"].default_value = 4
    tree.links.new(coords.outputs["Object"], scale.inputs[0])
    tree.links.new(scale.outputs[0], noise.inputs["Vector"])

    tint = tree.nodes.new("ShaderNodeMixRGB")
    tint.inputs[1].default_value = (*(c * 0.66 for c in color), 1)
    tint.inputs[2].default_value = (*(c * 1.34 for c in color), 1)
    tree.links.new(noise.outputs["Fac"], tint.inputs[0])
    tree.links.new(tint.outputs[0], shader.inputs["Base Color"])
    bump = tree.nodes.new("ShaderNodeBump")
    bump.inputs["Distance"].default_value = relief
    bump.inputs["Strength"].default_value = 0.32
    tree.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    return material


def box(name: str, center: tuple, size: tuple, material: bpy.types.Material, radius: float) -> bpy.types.Object:
    """Round the edges of a rectangular part with the given physical radius."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    if radius:
        bevel = obj.modifiers.new("Rounded edges", "BEVEL")
        bevel.width = radius
        bevel.segments = 5
    return obj


def light(position: tuple, target: tuple, power: float, size: float) -> None:
    """Aim a broad area light at the work surface."""
    bpy.ops.object.light_add(type="AREA", location=position)
    lamp = bpy.context.object
    lamp.data.energy = power
    lamp.data.size = size
    lamp.rotation_euler = (Vector(target) - lamp.location).to_track_quat("-Z", "Y").to_euler()


def dimensions() -> dict:
    """Read the same centimetre measurements used for the cutting sheet."""
    return json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))


def frame(scene, position, target, *, lens=None, scale=None, size=None):
    """Aim a perspective or orthographic camera without moving any of the checked parts."""
    if (lens is None) == (scale is None):
        raise ValueError("Provide either lens or scale for a camera.")
    if scene.camera is None:
        bpy.ops.object.camera_add(location=position)
        scene.camera = bpy.context.object
    camera = scene.camera
    camera.location = position
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()
    if scale is not None:
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = scale
    else:
        camera.data.type = "PERSP"
        camera.data.lens = lens
    if size:
        scene.render.resolution_x, scene.render.resolution_y = size


def select_device(scene) -> None:
    """Use Metal when visible to Cycles on macOS, with a portable CPU fallback."""
    requested = os.environ.get("BLENDER_DEVICE", "AUTO").upper()
    if requested not in {"AUTO", "CPU", "METAL"}:
        raise ValueError("BLENDER_DEVICE must be AUTO, CPU or METAL.")
    if sys.platform == "darwin" and requested != "CPU":
        preferences = bpy.context.preferences.addons["cycles"].preferences
        if any(item[0] == "METAL" for item in preferences.get_device_types(bpy.context)):
            preferences.compute_device_type = "METAL"
            preferences.refresh_devices()
            devices = [d for d in preferences.devices if d.type == "METAL"]
            if devices:
                for device in preferences.devices:
                    device.use = device.type == "METAL"
                scene.cycles.device = "GPU"
                print("Cycles Metal:", ", ".join(d.name for d in devices), flush=True)
                return
    if requested == "METAL":
        raise RuntimeError("No Metal GPU visible to Cycles. Use BLENDER_DEVICE=AUTO for CPU fallback.")
    scene.cycles.device = "CPU"
    print("Cycles CPU", flush=True)


def main() -> None:
    """Initialize an empty scene and save only after the lab has checked its geometry."""
    # Blender does not put the script directory on sys.path when started with -P.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if "--composition" in sys.argv:
        scene = bpy.context.scene
        compose = runpy.run_path(sys.argv[sys.argv.index("--composition") + 1])["compose"]
        compose(scene)
        select_device(scene)
        scene.render.resolution_x = 1620
        scene.render.resolution_y = 720
        scene.render.filepath = str(Path("opening.png").resolve())
        bpy.ops.render.render(write_still=True)
        return

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01
    scene.unit_settings.length_unit = "CENTIMETERS"
    scene.world = bpy.data.worlds.new("Daylight")
    if scene.world.node_tree is None:
        scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.86, 0.92, 1, 1)
    background.inputs["Strength"].default_value = 0.43
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    if bpy.app.version >= (4, 0, 0):
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    else:
        scene.view_settings.view_transform = "Filmic"
    scene.render.resolution_x = 1440
    scene.render.resolution_y = 880
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    views = json.loads(Path("out/views.json").read_text(encoding="utf-8"))
    model = runpy.run_path(sys.argv[sys.argv.index("--model") + 1])
    model["assemble"]()
    frame(scene, **views["preview"])
    scene.render.filepath = "//preview.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(Path("out/model.blend").resolve()), relative_remap=False)
    if "--render" in sys.argv:
        # Select the local accelerator only after saving a portable scene.
        select_device(scene)
        if "--preview" in sys.argv:
            # Keep at least 300 ppi when fitted to the largest cover slot (191 × 101 pt).
            width, height = scene.render.resolution_x, scene.render.resolution_y
            scale = min(1.0, max(0.5, min(796 / width, 421 / height)))
            scene.render.resolution_x = round(width * scale)
            scene.render.resolution_y = round(height * scale)
            bpy.ops.render.render(write_still=True)
            scene.render.resolution_x, scene.render.resolution_y = width, height
        scene.cycles.samples = 16
        # Reframe the same checked meshes for the lab without moving any parts.
        frame(scene, **views["lab"])
        scene.render.filepath = "//lab.png"
        bpy.ops.render.render(write_still=True)
    if "--views" in sys.argv:
        model["assembly_views"]()


if __name__ == "__main__":
    main()
