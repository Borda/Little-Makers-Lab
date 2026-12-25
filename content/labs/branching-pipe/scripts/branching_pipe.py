"""Build the open gravity junction and check the bottle, straw, cup and tray geometry.

Purpose: Give the lab illustration a dimensioned view of a funnel in a folded shelf that feeds two bent straws.
Scope: Read centimetres and millilitres from out/geometry.json. Check the seat of the funnel, the
    clay seal, both pinched poses and catch volumes, and the push that would tip the stand.
    Water levels show the arrangement during a pour. They do not predict the drained volume or the effect of pinching.
Usage: Run make model branching-pipe or make render branching-pipe from the project root.
Outputs: Add the stand with its shelf, open reservoir, clay plug, straw paths and matching cups to the studio and log clearances.
Failure: Raise ValueError before export on impassable straw paths, a loose funnel, a blocked clay
    plug, insufficient cup capacity or a stand that tips easily.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import cos, isclose, pi, radians, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _profile(name, x, y, profile, finish, *, close=True):
    """Turn a radial profile into a plastic wall or a water volume."""
    n = 64
    vertices = [(x + r * cos(i * tau / n), y + r * sin(i * tau / n), z) for r, z in profile for i in range(n)]
    faces = [
        (a + i, a + (i + 1) % n, b + (i + 1) % n, b + i)
        for a, b in pairwise(range(0, len(vertices), n))
        for i in range(n)
    ]
    if close:
        faces.extend((tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _cylinder(name, x, y, z, radius, depth, finish=None):
    """Place a disk, plug opening or stream on a vertical centreline."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    if finish is not None:
        obj.data.materials.append(finish)
    return obj


def _tube(path, inner, outer, finish, *, pinch=0):
    """Sweep both walls as one straw and leave its ends open."""
    n = 24
    vertices = []
    throat = len(path) - 3
    for i, point in enumerate(path):
        tangent = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        across = tangent.cross(Vector((0, 1, 0))).normalized()
        for radius in (outer, inner):
            # Flatten the section without squeezing through the wall.
            width = radius - pinch if i == throat else radius
            vertices.extend(
                point + width * cos(j * tau / n) * across + radius * sin(j * tau / n) * Vector((0, 1, 0))
                for j in range(n)
            )

    # Close only the thin end faces so both bores remain open.
    faces = []
    for a, b in pairwise(range(0, len(vertices), 2 * n)):
        for i in range(n):
            j = (i + 1) % n
            faces.extend(((a + i, b + i, b + j, a + j), (a + n + i, a + n + j, b + n + j, b + n + i)))
    for a in (0, len(vertices) - 2 * n):
        for i in range(n):
            j = (i + 1) % n
            faces.append((a + i, a + j, a + n + j, a + n + i))
    mesh = bpy.data.meshes.new("Hollow straw wall")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons[: -2 * n]:
        face.use_smooth = True
    obj = bpy.data.objects.new("Open straw", mesh)
    bpy.context.collection.objects.link(obj)
    inner_ring = throat * 2 * n + n
    bore_at_throat = (mesh.vertices[inner_ring].co - mesh.vertices[inner_ring + n // 2].co).length
    return obj, bore_at_throat


def _volume(profile):
    """Find the capacity in millilitres of stacked round frustums."""
    return sum(pi * (z1 - z0) * (r0 * r0 + r0 * r1 + r1 * r1) / 3 for (r0, z0), (r1, z1) in pairwise(profile))


def _seat(d):
    """Find how far above the clay plug the funnel rests in the hole of the shelf."""
    radius = d["shelf"]["hole_radius"] - d["bottle_wall"]
    neck = max(r for r, z in d["bottle_inner"] if z < 1)
    if not neck + 0.8 < radius < d["bottle_inner"][-1][0] - 0.5:
        raise ValueError("The hole must let the neck and straws through and hold the shoulder of the bottle")
    for (r0, z0), (r1, z1) in pairwise(d["bottle_inner"]):
        if r0 < radius <= r1:
            return z0 + (z1 - z0) * (radius - r0) / (r1 - r0)
    raise ValueError("The bottle needs a sloping shoulder at the hole")


def _shelf(d, front, top, middle, finish):
    """Fold one piece of card into a double shelf with a hole and lay its end on the box."""
    shelf = d["shelf"]
    width, thick, reach = d["stand"][0], shelf["board"], shelf["reach"]
    for name, start, end, high in (
        ("Shelf on the box", front - reach, front + shelf["glued"], top),
        ("Folded lower half", front - reach, front, top - thick),
    ):
        card = box(name, (0, (start + end) / 2, high - thick / 2), (width, end - start, thick), finish, 0.02)
        punch = _cylinder("Shelf opening", 0, middle, high, shelf["hole_radius"], 4 * thick)
        opening = card.modifiers.new("Funnel opening", "BOOLEAN")
        opening.object = punch
        bpy.context.view_layer.objects.active = card
        bpy.ops.object.modifier_apply(modifier=opening.name)
        bpy.data.objects.remove(punch, do_unlink=True)
    hit, _, _, _ = card.ray_cast(card.matrix_world.inverted() @ Vector((0, middle, top + 1)), Vector((0, 0, -1)))
    if hit:
        raise ValueError("The opening needs to pass both halves of the shelf")


def _check_stand(d, middle, front):
    """Print the push on the edge of the shelf that would tip the loaded stand forward."""
    weight, shelf, depth = d["weight"], d["shelf"], d["stand"][1]
    load = (weight["funnel"] + d["dose_ml"]) * (front - middle)
    margins = []
    for name, held in (("empty", weight["box"]), ("with the book", weight["box"] + weight["book"])):
        margins.append((held * depth / 2 - load) / shelf["reach"])
        print(f"Box {name}: the full funnel leaves {margins[-1]:.0f} g of push at the edge of the shelf.")
    if margins[-1] < 200:
        raise ValueError("The stand needs a heavier book")


def assemble() -> None:
    """Check that the two branches can drain into separate cups at the same height."""
    d = dimensions()
    tray_w, tray_d = d["tray"]
    stand_w, stand_d, stand_h = d["stand"]
    table = -0.44
    shelf_top = table + stand_h + d["shelf"]["board"]
    seat = _seat(d)
    top = shelf_top - seat
    stand_front = 1.2
    wall = d["bottle_wall"]
    inner_profile = [(r, top + z) for r, z in d["bottle_inner"]]
    widest = max(radius for radius, _ in inner_profile)
    y = stand_front - d["shelf"]["reach"] / 2
    hole = d["shelf"]["hole_radius"]
    if d["shelf"]["reach"] / 2 - hole < 2 or y + widest + wall > stand_front:
        raise ValueError("Leave 2 cm of card round the hole and keep the funnel clear of the box")
    plug_radius = inner_profile[0][0]
    plug_depth = d["plug_thickness"]
    spacing = d["inlet_spacing"]
    straw_r = d["straw_od"] / 2
    bore = d["straw_id"] / 2
    pinch = d["pinch_per_side"]
    dose = d["dose_ml"]
    cup_base = d["cup_base_radius"]
    cup_rim = d["cup_rim_radius"]
    cup_h = d["cup_height"]
    cup_floor = d["cup_floor"]
    cup_wall = d["cup_wall"]
    if not (
        0 < pinch < bore < straw_r
        and 2 * straw_r < spacing
        and spacing / 2 + straw_r < plug_radius
        and plug_depth < d["straw_straight_at_plug"]
    ):
        raise ValueError("Both holes must be inside the reservoir and leave the straw bores open")
    capacity = _volume(inner_profile)
    cup_capacity = _volume([(cup_base - cup_wall, cup_floor), (cup_rim - cup_wall, cup_h)])
    if min(capacity, cup_capacity) < dose:
        raise ValueError("Allow the full dose in the source or either cup")

    slate = material("Slate molded plastic", (0.117, 0.31, 0.35), (5, 5, 5), 0, 0.23)
    kraft = material("Corrugated kraft", (0.54, 0.30, 0.13), (11, 18, 8), 0.022)
    gold = material("Yellow masking tape", (0.94, 0.62, 0.11), (12, 12, 15), 0.004)
    straw = material("Coral bendable straw", (0.85, 0.20, 0.13), (1, 1, 1), 0, 0.29)
    clear = material("Translucent PET", (0.64, 0.86, 0.93), (1, 1, 1), 0, 0.18)
    clear_wall(clear)
    water = material("Bright blue water", (0.04, 0.39, 0.63), (1, 1, 1), 0, 0.24)
    liquid(water, (0.73, 0.90, 0.98), ripple=0.02)
    clay = material("Purple modelling clay", (0.27, 0.15, 0.58), (4, 4, 4), 0.007)
    label = material("Deep teal ink", (0.025, 0.079, 0.089), (1, 1, 1), 0)
    spill_tray = molded_basin(tray_w, tray_d, 0.44, 0.22, 0.8, 1.8, slate)
    tray_y = stand_front - 0.1 - tray_d / 2 - 0.44
    spill_tray.location = (0, tray_y, table)

    box("Cardboard stand", (0, stand_front + stand_d / 2, table + stand_h / 2), d["stand"], kraft, 0.13)
    pale = material("Pale kraft", (0.76, 0.53, 0.29), (11, 18, 8), 0.018)
    _shelf(d, stand_front, shelf_top, y, pale)
    for x in (-hole - 2.7, hole + 2.7):
        box("Splash tape", (x, stand_front - 5, shelf_top + 0.01), (5, 9.9, 0.02), gold, 0)
    box("Holding tape", (0, stand_front + 8, shelf_top + 0.01), (stand_w, 2, 0.02), gold, 0)
    _check_stand(d, y, stand_front)
    neck = [(plug_radius, top - plug_depth), *inner_profile]
    cut = neck[-1][1] - neck[0][1]
    if not isclose(cut, d["cut_length"], abs_tol=0.001):
        raise ValueError(f"The bottle top is {cut:.2f} cm long instead of {d['cut_length']} cm")
    bottle = [(r + wall, z) for r, z in neck] + list(reversed(neck))
    _profile("Open cut bottle", 0, y, [*bottle, bottle[0]], clear, close=False)
    rim = top + d["bottle_inner"][-1][1]
    tape_r = widest + wall
    wrap = [(tape_r, rim - 0.35), (tape_r + 0.04, rim - 0.35), (tape_r + 0.04, rim + 0.045)]
    wrap.extend([(widest - 0.03, rim + 0.045), (widest - 0.03, rim - 0.17), (widest, rim - 0.17)])
    _profile("Tape over cut edge", 0, y, [*wrap, wrap[0]], gold, close=False)
    # Show a partial charge during the pour. Water shapes illustrate placement without solving flow.
    fill_height = 4.1
    lower, upper = inner_profile[3:5]
    fill_z = top + fill_height
    fill_radius = lower[0] + (upper[0] - lower[0]) * (fill_z - lower[1]) / (upper[1] - lower[1])
    reservoir_fill = [(r - 0.006, z + 0.002) for r, z in inner_profile[:4]]
    _profile("Water in shared reservoir", 0, y, [*reservoir_fill, (fill_radius - 0.006, fill_z)], water)

    plug = _cylinder("Modelling clay plug", 0, y, top - plug_depth / 2, plug_radius, plug_depth, clay)
    angle = radians(d["bend_degrees"])
    bend = d["bend_radius"]
    vertical = d["straw_straight_at_plug"]
    excess = d["straw_length"] - vertical - bend * angle
    if not (0 < angle < pi / 2 and excess > 0):
        raise ValueError("Leave a straight end after the bend")
    outlet_x = spacing / 2 + bend * (1 - cos(angle)) + excess * sin(angle)
    outlet_z = top - vertical - bend * sin(angle) - excess * cos(angle)
    if not (
        2 * cup_rim < 2 * outlet_x
        and outlet_x + cup_rim < tray_w / 2
        and abs(y - tray_y) + cup_rim < tray_d / 2
        and d["gap"][0] <= outlet_z - cup_h <= d["gap"][1]
    ):
        raise ValueError("Each branch must end 1 to 2 cm over its own cup inside the tray")

    for side, letter in ((-1, "A"), (1, "B")):
        x = side * spacing / 2
        punch = _cylinder("Straw opening", x, y, top - plug_depth / 2, straw_r, 4 * plug_depth)
        opening = plug.modifiers.new("Snug straw opening", "BOOLEAN")
        opening.object = punch
        bpy.context.view_layer.objects.active = plug
        bpy.ops.object.modifier_apply(modifier=opening.name)
        bpy.data.objects.remove(punch, do_unlink=True)
        seal = [
            (straw_r, top - plug_depth),
            (straw_r + 0.15, top - plug_depth),
            (straw_r + 0.105, top - plug_depth - 0.2),
        ]
        seal.append((straw_r, top - plug_depth - 0.14))
        _profile("Clay seal", x, y, [*seal, seal[0]], clay, close=False)
        path = [Vector((x, y, top))]
        for i in range(21):
            a = i * angle / 20
            path.append(Vector((x + side * bend * (1 - cos(a)), y, top - vertical - bend * sin(a))))
        bend_end = path[-1]
        outlet = Vector((side * outlet_x, y, outlet_z))
        path.extend(bend_end.lerp(outlet, fraction) for fraction in (0.45, 0.50, 0.55, 1.0))
        tube, open_width = _tube(path, bore, straw_r, straw)
        pressed_tube, pinch_width = _tube(path, bore, straw_r, straw, pinch=pinch)
        if not isclose(open_width, 2 * bore, abs_tol=0.001) or not isclose(
            pinch_width, 2 * (bore - pinch), abs_tol=0.001
        ):
            raise ValueError(f"Branch {letter} bore widths are {open_width:.3f} and {pinch_width:.3f} cm")
        bpy.data.objects.remove(pressed_tube, do_unlink=True)
        length = sum((a - b).length for a, b in pairwise(path))
        mesh_inlet = max(v.co.z for v in tube.data.vertices)
        if not isclose(length, d["straw_length"], abs_tol=0.01) or not isclose(mesh_inlet, top, abs_tol=0.001):
            raise ValueError("Each 15 cm straw must start flush with the plug surface")
        # A pen ring shows where the fingers press, so both straws narrow at the same place.
        straight = (outlet - bend_end).normalized()
        if excess <= d["pinch_mark"]:
            raise ValueError("The pinch mark must sit on the straight part of the straw")
        ring_end = outlet - straight * (d["pinch_mark"] - 0.15)
        ring = [ring_end - straight * 0.3 * i / 5 for i in range(6)]
        _tube(ring, straw_r + 0.002, straw_r + 0.012, label)
        cup_x = side * outlet_x
        profile = [
            (cup_base - 0.08, 0),
            (cup_base, 0.12),
            (cup_rim - 0.04, cup_h - 0.25),
            (cup_rim + 0.09, cup_h - 0.13),
            (cup_rim + 0.08, cup_h - 0.04),
            (cup_rim, cup_h),
            (cup_rim - cup_wall, cup_h - 0.04),
            (cup_base - cup_wall, cup_floor),
        ]
        _profile("Matching open cup", cup_x, y, profile, clear)
        cup_level = 1.36
        cup_fill_r = cup_base - cup_wall + (cup_rim - cup_base) * (cup_level - cup_floor) / (cup_h - 0.04 - cup_floor)
        _profile(
            "Water in cup",
            cup_x,
            y,
            [(cup_base - cup_wall - 0.006, cup_floor + 0.002), (cup_fill_r - 0.006, cup_level)],
            water,
        )
        _cylinder("Water leaving outlet", cup_x, y, (outlet_z + cup_level) / 2, 0.11, outlet_z - cup_level, water)
        mark_y = y - cup_rim - 0.025
        box("Cup label", (cup_x, mark_y, 3.9), (2.1, 0.05, 2.0), gold, 0.025)
        bpy.ops.object.text_add(location=(cup_x - 0.61, mark_y - 0.03, 3.26), rotation=(pi / 2, 0, 0))
        mark = bpy.context.object
        mark.data.body = letter
        mark.data.size = 1.9
        mark.data.materials.append(label)
        print(
            f"Branch {letter}: length {length:.2f} cm, outlet {outlet_z:.2f} cm above the tray, "
            f"open bore {open_width * 10:.1f} mm, sample pinched bore {pinch_width * 10:.1f} mm."
        )

    # Ray through each cutout checks the actual plug mesh and clay separating the openings.
    bpy.context.view_layer.update()
    for x, expected_hit in ((-spacing / 2, False), (0, True), (spacing / 2, False)):
        origin = plug.matrix_world.inverted() @ Vector((x, y, top + 0.1))
        hit, _, _, _ = plug.ray_cast(origin, Vector((0, 0, -1)))
        if hit != expected_hit:
            raise ValueError("The plug must retain two open bores separated by clay")
    print(f"Funnel rests {seat:.2f} cm above the plug, {rim - shelf_top:.2f} cm of it stands above the shelf.")
    print(f"Bottle top {cut:.2f} cm from the neck opening, pinch mark {d['pinch_mark']} cm from each outlet.")
    print(
        f"Straw centres {spacing:.2f} cm apart; cup rim clearance {outlet_z - cup_h:.2f} cm. "
        f"Reservoir capacity {capacity:.0f} ml, each cup {cup_capacity:.0f} ml, dose {dose} ml."
    )
    surface = material("Pale limestone", (0.75, 0.70, 0.64), (7, 8, 9), 0.007)
    box("Table", (0, 0, -1.44), (210, 380, 2), surface, 0.2)
    light((-29, -26, 43), (0, 0, 12), 15000, 25)
    light((25, -5, 41), (0, 0, 12), 8200, 29)
