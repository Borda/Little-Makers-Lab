"""Build the three matching cream tubs and check their fill and lid seating.

Purpose: Give the illustrated opening a dimensioned representation of the three matching tubs
    and show possible appearances of liquid cream, foam and butter in buttermilk.
Scope: Dimensions are in centimetres and portions in millilitres. The initial filled volume is
    measured from the mesh. The foam and clumps provide visual references for observation only.
Usage: Run make model cream-butter or make lab cream-butter from the repository root.
Outputs: Add the tubs, lids, samples, table and lighting to the current Blender scene.
Failure: Raise ValueError if the cream, cap sleeves or assembled tubs interfere.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, pi, sin, tau

import bmesh
import bpy
from studio import box, dimensions, light, material


def _shell(name, x, profile, finish):
    """Revolve a wall profile with a single sealed end and an open mouth."""
    sides = 96
    angles = [tau * index / sides for index in range(sides)]
    points = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))]
    for start in range(0, len(points) - sides, sides):
        for index in range(sides):
            a = start + index
            b = start + (index + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    obj.location.x = x
    bpy.context.collection.objects.link(obj)
    return obj


def _liquid(name, x, bottom, depth, radius, finish):
    """Place a measured liquid reference inside a straight-walled tub."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, bottom + depth / 2))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    return obj


def assemble() -> None:
    """Check all tub mouths, lid sleeves, initial portions and side clearances."""
    d = dimensions()
    r, floor, rim = d["inner_radius"], d["floor"], d["rim_height"]
    wall, top_thickness = d["wall"], d["lid_top"]
    skirt, spacing = d["lid_skirt"], d["spacing"]
    outer = r + wall
    cap_inner = outer + d["lid_clearance"]
    cap_outer = cap_inner + d["lid_wall"]
    if not (0 < floor < rim and 0 < top_thickness < skirt and 0 < wall and outer < cap_inner < cap_outer):
        raise ValueError("The tubs need open mouths, a closed floor and fitted cap sleeves.")

    clear = material("Clear reusable plastic", (0.92, 0.98, 0.99), (6, 6, 6), 0.004, 0.12)
    plastic = clear.node_tree
    shader = plastic.nodes["Principled BSDF"]
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.45
    # Preserve the highlights of a thin clear wall while keeping the samples readable through it.
    see_through = plastic.nodes.new("ShaderNodeBsdfTransparent")
    blend = plastic.nodes.new("ShaderNodeMixShader")
    blend.inputs[0].default_value = 0.84
    plastic.links.new(shader.outputs[0], blend.inputs[1])
    plastic.links.new(see_through.outputs[0], blend.inputs[2])
    plastic.links.new(blend.outputs[0], plastic.nodes["Material Output"].inputs["Surface"])
    teal = material("Teal plastic", (0.052, 0.38, 0.39), (10, 10, 10), 0.01, 0.29)
    cream = material("Cream", (0.95, 0.87, 0.65), (8, 8, 8), 0.005, 0.19)
    foam = material("Whipped cream", (0.99, 0.91, 0.72), (19, 19, 20), 0.03, 0.6)
    gold = material("Butter clumps", (0.95, 0.54, 0.085), (15, 15, 15), 0.04, 0.41)
    buttermilk = material("Buttermilk", (0.59, 0.49, 0.34), (11, 11, 11), 0.005, 0.19)
    buttermilk.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.2
    body_profile = [(outer - 0.10, 0), (outer, 0.16), (outer, rim), (r, rim), (r, floor)]
    cap_profile = [
        (cap_outer - 0.08, 0),
        (cap_outer, 0.11),
        (cap_outer, skirt),
        (cap_inner, skirt),
        (cap_inner, top_thickness),
    ]
    fill_radius = r - 0.01
    dose = d["portion_ml"]
    depth = dose / (pi * fill_radius**2)

    # Build and measure each matched body and lid using the same two profiles.
    headrooms = []
    clearances = []
    overlaps = []
    volumes = []
    for index, x in enumerate((-spacing, 0, spacing)):
        body = _shell(f"Tub {index + 1}", x, body_profile, clear)
        lid = _shell(f"Screw cap {index + 1}", x, cap_profile, teal)
        lid.rotation_euler.x = pi
        lid.location.z = rim + top_thickness
        for rib in range(24):
            a = tau * rib / 24
            block = box(
                "Cap grip rib",
                (x + (cap_outer - 0.022) * cos(a), (cap_outer - 0.022) * sin(a), rim - 0.02),
                (0.10, 0.10, 0.42),
                teal,
                0.035,
            )
            block.rotation_euler.z = a

        sample = _liquid("Portion reference", x, floor, depth, fill_radius, cream)
        bpy.context.view_layer.update()
        mesh = bmesh.new()
        mesh.from_mesh(sample.data)
        volumes.append(mesh.calc_volume())
        mesh.free()
        body_rim = max(v.co.z for v in body.data.vertices)
        outside = max(v.co.xy.length for v in body.data.vertices)
        sleeve = min(v.co.xy.length for v in lid.data.vertices if isclose(v.co.z, skirt, abs_tol=0.00001))
        headrooms.append(body_rim - sample.location.z - sample.dimensions.z / 2)
        clearances.append(sleeve - outside)
        overlaps.append(body_rim - min((lid.matrix_world @ v.co).z for v in lid.data.vertices))
        if sample.dimensions.x / 2 >= r or not isclose(
            sample.location.z - sample.dimensions.z / 2, floor, abs_tol=0.00001
        ):
            raise ValueError("Each cream portion must sit on its tub floor and clear the wall.")
        if index != 0:
            bpy.data.objects.remove(sample, do_unlink=True)

    gap = spacing - 2 * cap_outer - 0.10
    if min(*headrooms, *clearances, *overlaps, gap) <= 0 or any(not isclose(v, dose, abs_tol=0.04) for v in volumes):
        raise ValueError("Measured dose, head space, cap seating or neighbouring tub clearance failed.")
    print(
        f"Portions {min(volumes):.2f} ml each; head space {min(headrooms):.2f} cm; "
        f"lid overlap {min(overlaps):.2f} cm; clearance between tubs at least {gap:.2f} cm"
    )

    # The second and third tubs show possible later stages rather than measured yields.
    _liquid("Illustrative whipped cream", 0, floor, depth * 1.35, fill_radius, foam)
    liquid_depth = depth * 0.63
    _liquid("Illustrative buttermilk", spacing, floor, liquid_depth, fill_radius, buttermilk)
    for index in range(32):
        a = index * 2.39996
        radial = 2.0 * (index / 32) ** 0.5
        size = 0.11 + 0.18 * (index % 7) / 6
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=2,
            radius=size,
            location=(radial * cos(a), radial * sin(a), floor + depth * 1.35 - size * 0.24),
        )
        bpy.context.object.name = "Whipped cream bubble"
        bpy.context.object.data.materials.append(foam)
    for x, y, size in (
        (-0.8, -1.02, 0.54),
        (0.31, -1.0, 0.60),
        (0.9, -0.5, 0.51),
        (-0.6, 0.28, 0.67),
        (0.56, 0.39, 0.61),
    ):
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=2, radius=size, location=(spacing + x, y, floor + liquid_depth + size * 0.22)
        )
        obj = bpy.context.object
        obj.name = "Illustrative butter clump"
        obj.scale = (1.3, 0.86, 0.74)
        obj.rotation_euler.z = x
        obj.data.materials.append(gold)

    table = material("Slate blue worktop", (0.26, 0.36, 0.47), (8, 8, 10), 0.009)
    box("Worktop", (0, 0, -0.45), (120, 110, 0.9), table, 0.06)
    light((-12, -9, 20), (0, 0, 2), 4350, 12)
    light((10, 9, 18), (0, 0, 3), 4900, 11)
