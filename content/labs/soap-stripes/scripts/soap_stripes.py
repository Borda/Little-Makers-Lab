"""Stage the soap-film observation and check the wand, solution dish and backdrop.

Purpose: Give the lab opening a single household setup with the film standing in its wand in front of a dark card.
Scope: Form the circular parts at centimetre scale and check that the film meets the inner rim, the whole ring dips below
    the solution while its handle leans on the dish rim, and the clay lump holds the wand on the tray in front of the
    folded card. Colour bands are illustrative.
Usage: Run make model soap-stripes or make render soap-stripes from the repository root.
Outputs: Add the parts, film, backdrop and lighting to the shared studio and print the assembly clearances.
Failure: Raise ValueError when the scene's fit cannot support the dipping and observation poses.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import acos, asin, cos, isclose, pi, sin, sqrt, tan, tau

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
    # The first bands sit near the top, as they do when the clock starts.
    stops = [
        (0.0, (0.045, 0.06, 0.1)),
        (0.5, (0.06, 0.09, 0.15)),
        (0.58, (0.12, 0.5, 0.48)),
        (0.67, (0.78, 0.56, 0.16)),
        (0.77, (0.75, 0.17, 0.38)),
        (0.86, (0.24, 0.17, 0.42)),
        (0.94, (0.05, 0.06, 0.11)),
    ]
    ramp.color_ramp.elements.remove(ramp.color_ramp.elements[1])
    ramp.color_ramp.elements[0].color = (*stops[0][1], 1)
    for at, colour in stops[1:]:
        ramp.color_ramp.elements.new(at).color = (*colour, 1)
    tree.links.new(ramp.outputs[0], shader.inputs["Base Color"])
    tree.links.new(ramp.outputs[0], shader.inputs["Emission Color"])
    return finish


def _clay_lump(d, floor, finish):
    """Press a rounded lump of clay onto the tray around the foot of the handle."""
    radius, height = d["clay"]["radius"], d["clay"]["height"]
    sphere = (radius**2 + height**2) / (2 * height)
    reach = acos((sphere - height) / sphere)
    profile = [(radius, 0)]
    profile += [
        (sphere * sin(a), sphere * cos(a) - sphere + height) for a in (reach * (1 - i / 12) for i in range(1, 12))
    ]
    profile.append((0.02, height))
    return _round_part("Clay lump", profile, (*d["clay_place"], floor), finish, fill=True)


def _check_dip(d):
    """Lean the handle on the rim, rest the far side of the ring on the floor and return the cover of solution."""
    ring = d["wand_bore"] + 2 * d["wand_rim"]
    rim, bore = d["dish_rim"], d["dish_bore"]
    if ring + 0.5 > bore:
        raise ValueError("The ring must lie inside the dish")
    tilt = asin(rim / sqrt(rim**2 + bore**2))
    highest = ring * tan(tilt) + d["wand_depth"] / cos(tilt)
    cover = d["solution_depth"] - highest
    if cover <= 0 or d["solution_depth"] >= rim:
        raise ValueError("The solution must cover the leaning ring and stay below the rim")
    return cover


def _stand_card(d, back, finish):
    """Stand the folded card behind the tray like an open book with its crease at the back."""
    half, height = d["card"]["size"][0] / 2, d["card"]["size"][1]
    turn = acos(d["card"]["spread"] / 2 / half)
    depth = half * sin(turn)
    for side in (-1, 1):
        leaf = box(
            "Dark backdrop leaf",
            (side * d["card"]["spread"] / 4, back + depth / 2, height / 2 - 0.5),
            (half, 0.05, height),
            finish,
            0.01,
        )
        leaf.rotation_euler.z = -side * turn
    return height - 0.5


def assemble() -> None:
    """Check the dip and the stand and stage the same wand used for all observations."""
    d = dimensions()
    x, y = d["clay_place"]
    bore = d["wand_bore"] / 2
    outside = bore + d["wand_rim"]
    half_depth = d["wand_depth"] / 2
    handle = d["handle_length"]
    z = d["handle_foot"] + handle - 0.1 + outside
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
    box(
        "Wand handle",
        (x, y, d["handle_foot"] + handle / 2),
        (d["handle_width"], 2 * half_depth, handle),
        wand_plastic,
        0.095,
    )

    _clay_lump(d, 0, material("Coral modelling clay", (0.8, 0.24, 0.15), (7, 7, 7), 0.02, 0.7))
    grip = d["clay"]["height"] - d["handle_foot"]
    if grip < 1.5 or z - outside - d["clay"]["height"] < 1:
        raise ValueError("The clay must hold the handle and stay clear of the ring")

    dish_x, dish_y = d["dish_place"]
    dish_inner = d["dish_bore"] / 2
    dish_outer = dish_inner + d["dish_wall"]
    floor = d["dish_floor"]
    rim = floor + d["dish_rim"]
    cover = _check_dip(d)
    ceramic = material("Mint glazed dipping dish", (0.33, 0.71, 0.64), (12, 12, 12), 0.004, 0.24)
    dish_profile = [(dish_outer, 0), (dish_outer, rim), (dish_inner, rim), (dish_inner, floor)]
    _round_part("Dipping dish", dish_profile, (dish_x, dish_y, 0), ceramic, fill=True)
    bath = material("Clear shallow bubble solution", (0.73, 0.9, 0.79), (2, 2, 2), 0, 0.12)
    bath.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 0.62
    _round_part("Solution", [(dish_inner, floor + d["solution_depth"])], (dish_x, dish_y, 0), bath, fill=True)

    tray_w, tray_d = d["tray"]
    dark = material("Matte charcoal card", (0.035, 0.041, 0.052), (18, 18, 21), 0.006)
    card_top = _stand_card(d, tray_d / 2 + 0.3, dark)
    if not (
        abs(dish_x) + dish_outer < tray_w / 2
        and abs(dish_y) + dish_outer < tray_d / 2
        and x + d["clay"]["radius"] < tray_w / 2
        and x - d["clay"]["radius"] > dish_x + dish_outer
        and x + outside < d["card"]["spread"] / 2
        and z + outside < card_top
    ):
        raise ValueError("The dish and clay must fit on the tray and the film must stay in front of the card")

    tray = material("Cream work tray", (0.79, 0.65, 0.48), (22, 22, 22), 0.004)
    box("Tray", (0, 0, -0.25), (tray_w, tray_d, 0.5), tray, 0.22)
    desk = material("Pale blue worktable", (0.28, 0.42, 0.52), (9, 9, 12), 0.008)
    box("Desk", (0, 0, -1.5), (100, 100, 2), desk, 0.08)
    light((-12, -14, 20), (0, 0, 4), 2100, 16)
    light((10, 4, 17), (0, 0, 5), 1700, 11)
    print(
        f"Wand opening {bore * 2:g} cm. Solution above the leaning ring {cover:.2f} cm. "
        f"Handle held {grip:.1f} cm deep in clay. Film top {z + bore:.2f} cm, card top {card_top:.1f} cm above the tray. "
        f"Same setup at {d['times_s']} s."
    )
