"""Stage the soap-film observation and check the wand, solution dish and backdrop.

Purpose: Give the lab opening a single household setup with the film visible in its wand above the dip dish.
Scope: Form the circular parts at centimetre scale and check that the film meets the inner rim, the whole ring can enter
    the shallow bath flat, and the mounted dark card and dish fit on the tray. Colour bands are illustrative.
Usage: Run make model soap-stripes or make render soap-stripes from the repository root.
Outputs: Add the parts, film, backdrop and lighting to the shared studio and print the assembly clearances.
Failure: Raise ValueError when the scene's fit cannot support the dipping and observation poses.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material

SIDES = 96


def _round_part(name, profile, location, finish, *, fill=False):
    """Sweep a dish, liquid surface or wand profile into a round mesh."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (a + i, a + (i + 1) % SIDES, a + SIDES + (i + 1) % SIDES, a + SIDES + i)
        for a in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if fill:
        faces.append(tuple(range(len(vertices) - SIDES, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    bpy.context.collection.objects.link(obj)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _film_surface():
    """Tint a static film to show where bands might be visible."""
    finish = bpy.data.materials.new("Illustrative soap-film colours")
    finish.use_nodes = True
    tree = finish.node_tree
    shader = tree.nodes["Principled BSDF"]
    shader.inputs["Roughness"].default_value = 0.18
    shader.inputs["Emission Strength"].default_value = 0.23
    grid = tree.nodes.new("ShaderNodeTexCoord")
    axes = tree.nodes.new("ShaderNodeSeparateXYZ")
    ramp = tree.nodes.new("ShaderNodeValToRGB")
    tree.links.new(grid.outputs["Generated"], axes.inputs[0])
    tree.links.new(axes.outputs["Y"], ramp.inputs[0])
    stops = [
        (0.0, (0.18, 0.08, 0.26)),
        (0.16, (0.21, 0.46, 0.61)),
        (0.33, (0.12, 0.66, 0.44)),
        (0.49, (0.81, 0.49, 0.15)),
        (0.61, (0.72, 0.16, 0.34)),
        (0.73, (0.19, 0.19, 0.57)),
        (0.84, (0.35, 0.71, 0.64)),
        (0.94, (0.025, 0.031, 0.062)),
    ]
    ramp.color_ramp.elements.remove(ramp.color_ramp.elements[1])
    ramp.color_ramp.elements[0].color = (*stops[0][1], 1)
    for at, colour in stops[1:]:
        ramp.color_ramp.elements.new(at).color = (*colour, 1)
    tree.links.new(ramp.outputs[0], shader.inputs["Base Color"])
    tree.links.new(ramp.outputs[0], shader.inputs["Emission Color"])
    return finish


def assemble() -> None:
    """Check the circular fit and stage the same wand used for all observations."""
    d = dimensions()
    x, y, z = d["wand_center"]
    bore = d["wand_bore"] / 2
    outside = bore + d["wand_rim"]
    half_depth = d["wand_depth"] / 2
    wand_plastic = material("Saffron bubble wand", (0.93, 0.37, 0.065), (18, 18, 18), 0.003, 0.27)
    ring_profile = [
        (bore, -half_depth),
        (outside, -half_depth),
        (outside, half_depth),
        (bore, half_depth),
        (bore, -half_depth),
    ]
    ring = _round_part("Wand ring", ring_profile, (x, y, z), wand_plastic)
    film = _round_part("Film", [(bore, 0)], (x, y, z), _film_surface(), fill=True)
    for obj in (ring, film):
        obj.rotation_euler.x = pi / 2
    for rim_vertex, film_vertex in zip(ring.data.vertices[:SIDES], film.data.vertices, strict=True):
        if not isclose((rim_vertex.co.xy - film_vertex.co.xy).length, 0, abs_tol=1e-6):
            raise ValueError("The film must meet the wand's entire inner rim")

    handle = d["handle_length"]
    box(
        "Wand handle",
        (x + outside - 0.1 + handle / 2, y, z),
        (handle, 2 * half_depth, d["handle_width"]),
        wand_plastic,
        0.095,
    )

    dish_inner = d["dish_bore"] / 2
    dish_outer = dish_inner + d["dish_wall"]
    floor = d["dish_floor"]
    rim = d["dish_height"]
    depth = d["solution_depth"]
    ceramic = material("Mint glazed dipping dish", (0.33, 0.71, 0.64), (12, 12, 12), 0.004, 0.24)
    dish_profile = [(dish_outer, 0), (dish_outer, rim), (dish_inner, rim), (dish_inner, floor)]
    _round_part("Dipping dish", dish_profile, (x, y, 0), ceramic, fill=True)
    bath = material("Clear shallow bubble solution", (0.73, 0.9, 0.79), (2, 2, 2), 0, 0.12)
    bath.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.62
    _round_part("Solution", [(dish_inner, floor + depth)], (x, y, 0), bath, fill=True)
    if not (outside < dish_inner and 2 * half_depth < depth < rim - floor and z - outside > rim):
        raise ValueError("A flat dip needs clearance and the lifted ring must clear the dish")

    tray_w, tray_d = d["tray"]
    card_w, card_h = d["card"]
    card_y = tray_d / 2 - 0.45
    if not (
        abs(x) + dish_outer < tray_w / 2
        and abs(y) + dish_outer < card_y < tray_d / 2
        and abs(x) + outside < card_w / 2
        and z + outside < card_h
    ):
        raise ValueError("The dish must stay on the tray and the upright film must stay inside the backdrop")
    dark = material("Matte charcoal card", (0.035, 0.041, 0.052), (18, 18, 21), 0.006)
    box("Dark backdrop", (0, card_y, card_h / 2), (card_w, 0.14, card_h), dark, 0.04)
    box("Folded card foot", (0, card_y - 1.15, 0.07), (card_w, 2.3, 0.14), dark, 0.04)

    tray = material("Cream work tray", (0.79, 0.65, 0.48), (22, 22, 22), 0.004)
    box("Tray", (0, 0, -0.25), (tray_w, tray_d, 0.5), tray, 0.22)
    desk = material("Pale blue worktable", (0.28, 0.42, 0.52), (9, 9, 12), 0.008)
    box("Desk", (0, 0, -1.5), (100, 100, 2), desk, 0.08)
    light((-12, -14, 20), (0, 0, 4), 2100, 16)
    light((10, 4, 17), (0, 0, 5), 1700, 11)
    print(
        f"Wand opening {bore * 2:g} cm. Flat-dip side clearance {dish_inner - outside:.2f} cm. "
        f"Bath above fully dipped ring {depth - 2 * half_depth:.2f} cm. "
        f"Same setup at {d['times_s']} s."
    )
