"""Model the cardboard viewfinder for comparing openings in tree canopies.

Purpose: Check the card, evenly spaced threads and taped ends and show the finished frame from beneath.
Scope: Dimensions are centimetres from dimensions.yaml. Canopy leaves in the background illustrate the viewing
    direction and are excluded from the structural checks and any interpretation of real canopy coverage.
Usage: Run make model canopy-window or make render canopy-window from the project root.
Outputs: Add the viewfinder, illustrative foliage and lighting to the scene and print the verified apertures.
Failure: The model stops if threads cannot be taped entirely onto the border or the cells are unevenly spaced.
Used by: The shared Blender studio and the illustrated lab build.
"""

from math import cos, isclose, pi, sin
from random import Random

import bpy
from studio import box, dimensions, light, material


def _foliage() -> None:
    """Place dark leaf clusters well beyond the viewer to suggest a canopy."""
    rng = Random(23)
    vertices: list[tuple[float, float, float]] = []
    faces: list[tuple[int, ...]] = []
    for centre_x, centre_y in ((-19, -8), (-11, 12), (13, 14), (22, -9)):
        for _ in range(24):
            x = centre_x + rng.uniform(-12, 12)
            y = centre_y + rng.uniform(-12, 12)
            z = rng.uniform(42, 52)
            angle = rng.uniform(0, 2 * pi)
            size = rng.uniform(1.7, 4)
            first = len(vertices)
            for forward, side in ((-1, 0), (-0.55, -0.37), (0.25, -0.49), (1, 0), (0.26, 0.46), (-0.56, 0.38)):
                vertices.append(
                    (
                        x + size * (forward * cos(angle) - side * sin(angle)),
                        y + size * (forward * sin(angle) + side * cos(angle)),
                        z + side,
                    )
                )
            faces.append(tuple(range(first, first + 6)))
    mesh = bpy.data.meshes.new("Illustrative canopy leaves")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    canopy = bpy.data.objects.new("Canopy context", mesh)
    bpy.context.collection.objects.link(canopy)
    for shade in ((0.08, 0.24, 0.04), (0.20, 0.39, 0.05), (0.12, 0.29, 0.11)):
        mesh.materials.append(material("Leaf green", shade, (21, 21, 21), 0.06))
    for face in mesh.polygons:
        face.material_index = rng.randrange(3)
    sky = material("Bright overcast sky", (0.76, 0.91, 1), (12, 12, 12), 0.0)
    surface = sky.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Emission Color"].default_value = (0.76, 0.89, 1, 1)
    surface.inputs["Emission Strength"].default_value = 0.8
    box("Overcast backdrop", (0, 0, 63), (160, 160, 1), sky, 0)


def assemble() -> None:
    """Place the frame and confirm that threads cross the aperture within their tape."""
    d = dimensions()
    outer, opening, thickness = d["card_width"], d["opening"], d["card_thickness"]
    span, diameter, count = d["thread_length"], d["thread_diameter"], d["cells_across"]
    tape_length, tape_width = d["tape_length"], d["tape_width"]
    rim = (outer - opening) / 2
    tape_centre = (outer + opening) / 4
    cell = opening / count
    if not 0 < rim or not 1 < count or not tape_width < cell or not tape_length <= rim:
        raise ValueError("The opening, cells and tape must leave a usable card border")
    if not opening / 2 < tape_centre - tape_length / 2 < span / 2 < tape_centre + tape_length / 2:
        raise ValueError("Each thread should cover the opening and end under the tape")
    card = material("Reused brown cardboard", (0.47, 0.25, 0.105), (21, 21, 21), 0.04)
    thread = material("Dark blue thread", (0.018, 0.045, 0.08), (11, 11, 11), 0.02)
    tape = material("Paper tape", (0.81, 0.63, 0.36), (14, 14, 14), 0.018)
    for sign in (-1, 1):
        inset = tape_centre * sign
        box("Card border", (inset, 0, 0), (rim, outer, thickness), card, 0)
        box("Card border", (0, inset, 0), (opening, rim, thickness), card, 0)
    for index in range(1, count):
        offset = index * cell - opening / 2
        for across in (True, False):
            z = thickness / 2 + diameter * (0.5 if across else 1.5)
            centre = (0, offset, z) if across else (offset, 0, z)
            size = (span, diameter, diameter) if across else (diameter, span, diameter)
            strand = box("Taut thread", centre, size, thread, diameter / 4)
            if not isclose(max(strand.dimensions), span, abs_tol=0.00001):
                raise ValueError("The modelled thread length does not match the cut length")
            for sign in (-1, 1):
                along = sign * tape_centre
                tack_z = z + diameter * (0.5 + 1 / 6)
                pos = (along, offset, tack_z) if across else (offset, along, tack_z)
                tack = (tape_length, tape_width, diameter / 3) if across else (tape_width, tape_length, diameter / 3)
                box("Tape over thread end", pos, tack, tape, 0)
    _foliage()
    light((2, -15, -16), (0, 0, 0), 3000, 28)
    print(f"{count} × {count} cells at {cell:g} cm; {span:g} cm threads taped to the {rim:g} cm border")
