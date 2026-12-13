"""Build a miniature bag with its fold closure and measure variant clearances.

Purpose: Give the splash-test artwork a reference for the doubled film, two peg jaws and tissue.
Scope: Read centimetres from the geometry file. Model the flattened bag as thin plastic around a folded tissue. The folded mouth geometry is illustrative and cannot establish how well it seals.
Usage: Run make model dry-pack or make render dry-pack from the repository root.
Outputs: Build a tray and the bag meshes for one, two and three folds and report the remaining interior length.
Failure: A tissue can never intersect the closure, and unsafe fitting of the illustration parts stops scene output.
Used by: The local model and realistic artwork workflow for the dry pack lab.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _film(d: dict, folds: int, plastic, seam):
    """Shape the upper and lower film around the flattened tissue."""
    width, length = d["bag_width"], d["bag_length"]
    step = d["fold_width"]
    base = -length / 2 - 1.5
    tip = base + length - (folds - 1) * step
    outline = [
        (-width / 2 + 0.23, base),
        (width / 2 - 0.23, base),
        (width / 2, base + 0.28),
        (width / 2, tip),
        (-width / 2, tip),
        (-width / 2, base + 0.28),
    ]
    vertices = [(x, y, z) for z in (0.05, 0.17) for x, y in outline]
    # The upper sheet tents locally over the tissue and joins to the welded side margins.
    vertices.append((0, base + 4.5, 0.63))
    vertices.append((0, base + 8.9, 0.59))
    faces = [
        tuple(reversed(range(6))),
        (6, 7, 12),
        (7, 8, 12),
        (8, 9, 13, 12),
        (9, 10, 13),
        (10, 11, 12, 13),
        (11, 6, 12),
    ]
    faces += [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)]
    mesh = bpy.data.meshes.new("Flattened freezer bag")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    body = bpy.data.objects.new("Thin clear film", mesh)
    bpy.context.collection.objects.link(body)
    mesh.materials.append(plastic)
    mesh.materials.append(seam)
    for face in mesh.polygons[-6:]:
        face.material_index = 1
    layers = []
    for layer in range(folds):
        z = 0.18 + 0.09 * layer
        width_change = 0.06 * layer
        layers.append(box("Rounded fold", (0, tip - step / 2, z), (width - width_change, step, 0.085), seam, 0.039))
    return body, layers


def _pegs(d: dict, layers: list, wood, steel) -> list:
    """Seat the peg jaws at the two ends of the folded seam."""
    top = layers[-1].location.z + layers[-1].dimensions.z / 2
    roll = layers[0]
    clips = []
    length = d["peg_length"]
    for side in (-1, 1):
        x = side * (d["bag_width"] / 2 - 0.77)
        y = roll.location.y + length / 2 - 0.25
        for z in (top + 0.19, 0.18 - 0.043 - 0.095):
            clips.append(box("Wood peg jaw", (x, y, z), (1.20, length, 0.36 if z > 0 else 0.18), wood, 0.083))
        bracket = box("Peg spring", (x, y + 0.48, (top + 0.05) / 2), (1.30, 0.20, top + 0.32), steel, 0.094)
        clips.append(bracket)
    return clips


def _check_fit(d: dict, folds: int, body, layers: list, tissue, pegs: list) -> None:
    """Check clearance to the closure and whether pegs reach across the outer film."""
    bpy.context.view_layer.update()
    corners = [body.matrix_world @ vertex.co for vertex in body.data.vertices[:6]]
    lower_edge, upper_edge = min(p.y for p in corners), max(p.y for p in corners)
    film_width = max(p.x for p in corners) - min(p.x for p in corners)
    roll = layers[0]
    fold_width = roll.dimensions.y
    closure_start = roll.location.y - fold_width / 2
    t_left = tissue.location.x - tissue.dimensions.x / 2
    t_top = tissue.location.y + tissue.dimensions.y / 2
    clearance = closure_start - t_top
    if not (
        isclose(film_width, d["bag_width"], abs_tol=0.00001)
        and isclose(upper_edge - lower_edge, d["bag_length"] - (folds - 1) * fold_width, abs_tol=0.00001)
        and isclose(fold_width, d["fold_width"], abs_tol=0.00001)
        and len(layers) == folds
        and clearance >= 2
        and abs(t_left) < film_width / 2
    ):
        raise ValueError(f"Tissue and fold do not fit for {folds} turns")
    for jaw in pegs[::3]:
        x, y, _ = jaw.location
        if not (
            abs(x) + jaw.dimensions.x / 2 < film_width / 2
            and closure_start < y - jaw.dimensions.y / 2 < upper_edge
            and y + jaw.dimensions.y / 2 < d["tray_length"] / 2
        ):
            raise ValueError("Each jaw must overlap the folded seam within the tray")
    print(
        f"Bag fit verified: {folds} × {fold_width:g} cm, {closure_start - lower_edge:g} cm below seam, {clearance:g} cm to tissue"
    )


def assemble() -> None:
    """Check all fold counts and show the two-fold closure on a shallow tray."""
    d = dimensions()
    film = material("Clear slightly blue film", (0.75, 0.91, 0.96), (7, 23, 24), 0.010, 0.25)
    film.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.90
    seam = material("Blue sealed film rim", (0.052, 0.43, 0.62), (10, 24, 21), 0.011, 0.24)
    seam.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.38
    wood = material("Birch clothes pegs", (0.67, 0.40, 0.19), (11, 0.8, 12), 0.023)
    steel = material("Peg spring", (0.16, 0.19, 0.23), (20, 20, 20), 0.009, 0.39)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.83
    paper = material("Folded white tissue", (0.91, 0.91, 0.83), (28, 29, 22), 0.027)
    tray_material = material("Mint enamel", (0.17, 0.56, 0.42), (10, 10, 6), 0.014, 0.32)
    width, length = d["tray_width"], d["tray_length"]
    box("Tray floor", (0, 0, -0.31), (width, length, 0.30), tray_material, 0.14)
    for side in (-1, 1):
        box("Tray side", (side * (width / 2 - 0.15), 0, 0.20), (0.30, length, 0.88), tray_material, 0.14)
        box("Tray end", (0, side * (length / 2 - 0.15), 0.20), (width, 0.30, 0.88), tray_material, 0.14)
    tissue_y = -d["bag_length"] / 2 - 1.5 + 6
    tissue = box("Detecting tissue", (0, tissue_y, 0.18), (d["tissue_width"], d["tissue_length"], 0.23), paper, 0.10)
    for folds in d["fold_counts"]:
        body, layers = _film(d, folds, film, seam)
        pegs = _pegs(d, layers, wood, steel)
        _check_fit(d, folds, body, layers, tissue, pegs)
        if folds != 2:
            for obj in [body, *layers, *pegs]:
                bpy.data.objects.remove(obj, do_unlink=True)
    # Droplets mark the splash path. The full pouring distance is shown in the schematic.
    water = material("Falling water", (0.43, 0.73, 0.93), (1, 1, 1), 0.002, 0.12)
    water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.65
    y = d["bag_length"] / 2 - 1.5 - 1.5 * d["fold_width"]
    for z, size in ((0.8, 0.21), (1.6, 0.19), (2.7, 0.15), (4.1, 0.11)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=size, location=Vector((0, y, z)))
        drop = bpy.context.object
        drop.name = "Water droplet"
        drop.scale.z = 1.4
        drop.data.materials.append(water)
        for polygon in drop.data.polygons:
            polygon.use_smooth = True
    background = material("Light birch", (0.61, 0.43, 0.27), (0.35, 10, 19), 0.019)
    box("Table", (0, 0, -1.46), (170, 140, 2), background, 0.20)
    light((-18, -16, 35), (0, 0, 1), 12500, 27)
    light((19, 11, 23), (0, 0, 1), 5200, 20)
