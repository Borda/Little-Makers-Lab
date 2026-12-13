"""Assemble the clipped wing and measure its flat and tilted positions.

Purpose: Check the distance between the root and tip and the fit of the paper in the adult's clothespin.
Scope: Read centimetres from out/geometry.json. Test nominal positive and negative pitch and a flat wing.
    The wing is a flat plate in this model and the cardboard fan rests nearby in the opening view.
Usage: Run make model paper-wing or make lab paper-wing from the repository root.
Outputs: Add the paper wing, wooden clip, fan and desk to the current Blender scene.
Failure: Reject a malformed wing, insufficient grip or a wrong direction of tilt before Blender saves the scene.
Used by: The paper-wing model check and the opening render in the illustrated edition.
"""

from math import atan2, degrees, isclose, pi, radians

import bpy
from studio import box, dimensions, light, material


def _check_fit(d, wing, jaws, angle):
    """Measure jaw contact and chord slope in each wing presentation."""
    bpy.context.view_layer.update()
    nose, tail, far_tail, far_nose = [wing.matrix_world @ v.co for v in wing.data.vertices]
    chord = tail - nose
    spans = ((far_nose - nose).length, (far_tail - tail).length)
    if any(not isclose(span, d["wing_span"], abs_tol=0.00001) for span in spans):
        raise ValueError("Measured span differs from the paper rectangle")
    if not isclose(chord.length, d["wing_chord"], abs_tol=0.00001):
        raise ValueError("Measured chord differs from the paper rectangle")
    slope = degrees(atan2(-chord.z, chord.y))
    if not isclose(slope, angle, abs_tol=0.0001):
        raise ValueError("The edge facing the airflow is tilted the wrong way")

    # The midpoint of the root is against both jaw faces in their rotated frame.
    root = (nose + tail) / 2
    for side, jaw in jaws:
        local = jaw.matrix_world.inverted() @ root
        face_distance = side * local.z + d["jaw_thickness"] / 2
        if not isclose(abs(face_distance), d["paper_thickness"] / 2, abs_tol=0.00001):
            raise ValueError("The jaw does not meet the paper surface")
        if not isclose(d["jaw_length"] / 2 - local.x, d["grip_depth"], abs_tol=0.00001) or not isclose(
            local.y, 0, abs_tol=0.00001
        ):
            raise ValueError("The clip must grip the middle of the short edge with the specified overlap")
    print(
        f"Wing fit verified: {round(slope)}° tilt, {d['wing_span']:g} × {chord.length:g} cm wing, "
        f"{d['grip_depth']:g} cm jaw overlap"
    )


def assemble() -> None:
    """Grip the paper in a clip and verify the three equal-height tests."""
    d = dimensions()
    span, chord = d["wing_span"], d["wing_chord"]
    thickness = d["paper_thickness"]
    jaw_length, jaw_width, jaw_thickness = d["jaw_length"], d["jaw_width"], d["jaw_thickness"]
    grip = d["grip_depth"]
    if not (0 < grip < min(span, jaw_length) and 0 < jaw_width < chord and 0 < thickness < jaw_thickness):
        raise ValueError("The paper and clip must leave a free wing tip")
    wood = material("Beech clip", (0.67, 0.43, 0.20), (4, 17, 26), 0.009)
    paper = material("Mint cardstock", (0.025, 0.46, 0.35), (17, 17, 17), 0.005)
    steel = material("Clip spring", (0.19, 0.22, 0.25), (2, 2, 2), 0.002, 0.45)

    # An empty keeps the root, paper and clip together while controlling pitch.
    assembly = bpy.data.objects.new("Wing and clip", None)
    bpy.context.collection.objects.link(assembly)
    assembly.location.z = jaw_thickness + thickness / 2
    jaws = [
        (
            side,
            box(
                "Wooden clip jaw",
                (-jaw_length / 2, 0, side * (thickness + jaw_thickness) / 2),
                (jaw_length, jaw_width, jaw_thickness),
                wood,
                0.07,
            ),
        )
        for side in (-1, 1)
    ]
    for _, jaw in jaws:
        jaw.parent = assembly
    bpy.ops.mesh.primitive_torus_add(
        major_radius=0.35, minor_radius=0.06, location=(-2.8, 0, 0), rotation=(pi / 2, 0, 0)
    )
    spring = bpy.context.object
    spring.name = "Clothespin spring"
    spring.data.materials.append(steel)
    spring.parent = assembly
    mesh = bpy.data.meshes.new("Paper rectangle")
    vertices = [
        (-grip, -chord / 2, 0),
        (-grip, chord / 2, 0),
        (span - grip, chord / 2, 0),
        (span - grip, -chord / 2, 0),
    ]
    mesh.from_pydata(vertices, [], [(0, 1, 2, 3)])
    mesh.update()
    wing = bpy.data.objects.new("Paper wing", mesh)
    bpy.context.collection.objects.link(wing)
    wing.parent = assembly
    wing.data.materials.append(paper)
    modifier = wing.modifiers.new("Paper thickness", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 0

    # Check the held geometry high enough that the wing has free motion.
    tabletop_height = assembly.location.z
    assembly.location.z = 8
    for angle in d["tilts"]:
        assembly.rotation_euler.x = -radians(angle)
        _check_fit(d, wing, jaws, angle)
    assembly.rotation_euler.x = 0
    assembly.location.z = tabletop_height
    # Lay the fan behind the wing for the tabletop opening. The adult holds the clip during the test.
    cardboard = material("Fan cardboard", (0.46, 0.26, 0.11), (8, 8, 19), 0.011)
    fan = box("Cardboard hand fan", (1, 9.5, 0.15), (d["fan_length"], d["fan_width"], 0.30), cardboard, 0.08)
    fan.rotation_euler.z = -radians(8)
    tabletop = material("Pale blue desk", (0.42, 0.53, 0.67), (9, 9, 9), 0.01)
    box("Table", (0, 0, -0.5), (130, 120, 1), tabletop, 0.15)
    light((2, -25, 30), (3, 0, 1), 8900, 25)
    light((-20, 17, 21), (3, 0, 1), 4500, 29)
