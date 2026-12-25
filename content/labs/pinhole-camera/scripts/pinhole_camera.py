"""Check the shoebox camera and the path from the torch through the hole to the screen.

Purpose: Check that the screen frame seats in both slits, that the lid clears it and that every spot lands in the window.
Scope: Work in centimetres from out/geometry.json. A central line through the measured opening locates the ideal
    image centre on the paper. Further lines check the view of the eye over the back wall. The studio lighting
    illustrates the central trial. It cannot establish the brightness, shape or visibility of a real spot.
Usage: Run make model pinhole-camera or make render pinhole-camera at the project root.
Outputs: Add the box, screen, books, torch and table to the shared scene and print measured geometry.
Failure: Raise ValueError before export on a part that does not fit, a blocked opening, a missed screen or a hidden spot.
Used by: tools/studio.py in the per-lab working directory prepared by tools/build.py.
"""

from math import isclose, pi, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _pierce(sheet, d, height):
    """Cut the round opening through one sheet of the front end."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=d["hole_diameter"] / 2, depth=2, rotation=(0, pi / 2, 0), location=(0, 0, height)
    )
    cutter = bpy.context.object
    hole = sheet.modifiers.new("Pinhole", "BOOLEAN")
    hole.object = cutter
    hole.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = sheet
    bpy.ops.object.modifier_apply(modifier=hole.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _camera_box(d, base, looks):
    """Build the open shoebox with a slit in each long wall and a black front end."""
    skin, ink = looks
    long, wide, high, wall = d["box_length"], d["box_width"], d["box_height"], d["wall"]
    middle = base + high / 2
    front = box("Front end", (wall / 2, 0, middle), (wall, wide, high), skin, 0)
    face = box("Black front", (-0.015, 0, middle), (0.03, wide, high), ink, 0)
    for sheet in (front, face):
        _pierce(sheet, d, base + d["hole_in_box"])
    box("Back end", (long - wall / 2, 0, middle), (wall, wide, high), skin, 0.03)
    box("Box floor", (long / 2, 0, base + wall / 2), (long, wide, wall), skin, 0.03)
    # A slit runs from the rim down to the floor and splits each long wall.
    near, far = d["screen_distance"] - d["slit"] / 2, d["screen_distance"] + d["slit"] / 2
    for side in (-1, 1):
        y = side * (wide - wall) / 2
        box("Side in front", (near / 2, y, middle), (near, wall, high), skin, 0)
        box("Side behind", ((far + long) / 2, y, middle), (long - far, wall, high), skin, 0)
    return face


def _lid(d, base, skin):
    """Push the shortened lid over the front chamber, up to the slits."""
    top, wall, rim = base + d["box_height"], d["wall"], d["lid_rim"]
    reach, half = d["lid_length"], d["box_width"] / 2 + d["lid_play"]
    left = -d["lid_play"] - wall
    box("Lid top", (left + reach / 2, 0, top + wall / 2), (reach, 2 * (half + wall), wall), skin, 0.03)
    box("Lid front rim", (left + wall / 2, 0, top - rim / 2), (wall, 2 * (half + wall), rim), skin, 0.03)
    for side in (-1, 1):
        y = side * (half + wall / 2)
        box("Lid side rim", (left + reach / 2, y, top - rim / 2), (reach, wall, rim), skin, 0.03)
    return left + reach


def _screen(d, base, card, paper):
    """Stand the U-shaped frame in both slits and tape the paper on the side of the child."""
    x, foot = d["screen_distance"], base + d["wall"]
    wide, high, side, bar, thick = (
        d[key] for key in ("frame_width", "frame_height", "frame_side", "frame_bar", "frame_thickness")
    )
    for end in (-1, 1):
        box("Frame side", (x, end * (wide - side) / 2, foot + high / 2), (thick, side, high), card, 0)
    box("Frame bar", (x, 0, foot + bar / 2), (thick, wide - 2 * side, bar), card, 0)
    behind = x + thick / 2 + 0.01
    sheet = box("Screen paper", (behind, 0, foot + high / 2), (0.02, d["paper_width"], d["paper_height"]), paper, 0)
    return sheet, foot


def _torch(d, ink, yellow):
    """Lay out a torch with a wide head, a slim handle and its glass at the pivot."""
    teal = material("Teal moulded plastic", (0.03, 0.42, 0.40), (16, 16, 16), 0.008, 0.3)
    glass = material("Pale torch lens", (1, 0.94, 0.72), (1, 1, 1), 0, finish="plain")
    red = material("Red plastic switch", (0.75, 0.05, 0.03), (16, 16, 16), 0.004)
    wide, slim, length, head = d["torch_radius"], d["handle_radius"], d["torch_length"], d["head_length"]
    bpy.ops.object.empty_add()
    torch = bpy.context.object
    torch.name = "Torch"

    def turned(name, start, depth, back, front, finish):
        """Add a round part measured back from the glass, with its own radius at each end."""
        bpy.ops.mesh.primitive_cone_add(
            vertices=96,
            depth=depth,
            radius1=back,
            radius2=front,
            location=(-start - depth / 2, 0, 0),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.parent = torch
        part.data.materials.append(finish)
        for face in part.data.polygons:
            face.use_smooth = len(face.vertices) == 4
        bevel = part.modifiers.new("Soft rim", "BEVEL")
        bevel.width = min(0.08, depth / 4)
        bevel.segments = 3
        return part

    lens = turned("Lens", 0, 0.08, wide * 0.84, wide * 0.84, glass)
    turned("Bezel", 0.08, 1.1, wide, wide, teal)
    turned("Head", 1.18, head - 1.18, slim, wide * 0.97, teal)
    handle = turned("Handle", head, length - head - 0.5, slim, slim, yellow)
    turned("Tail", length - 0.5, 0.5, slim, slim, ink)
    switch = box("Switch", (-head - 1.7, -slim, 0.2), (1.5, 0.4, 0.7), red, 0.18)
    switch.parent = torch
    bpy.ops.object.light_add(type="SPOT", location=(0.01, 0, 0), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object
    lamp.parent = torch
    lamp.data.energy = 9000
    lamp.data.color = (1, 0.76, 0.39)
    lamp.data.shadow_soft_size = 0.06
    lamp.data.spot_size = radians(48)
    lamp.data.spot_blend = 0.8
    return torch, lens, lamp, handle


def _books(d, thicknesses, middle, first=0):
    """Stack closed books around a point on the table and return the height of the top cover."""
    pages = material("Cream book pages", (0.88, 0.80, 0.62), (30, 30, 2), 0.006, finish="paper")
    colours = [(0.05, 0.27, 0.52), (0.72, 0.13, 0.08), (0.05, 0.36, 0.17), (0.31, 0.17, 0.55)]
    long, deep = d["book_size"] if first == 0 else d["base_book_size"]
    top = 0
    for i, thick in enumerate(thicknesses, first):
        cover = material(f"Book cover {i + 1}", colours[i % 4], (18, 18, 18), 0.006, finish="paper")
        for z in (top + 0.1, top + thick - 0.1):
            box("Book cover", (middle, 0, z), (long, deep, 0.2), cover, 0.03)
        # The spine faces away from the camera, so the pages stay visible.
        box("Book spine", (middle, deep / 2 - 0.1, top + thick / 2), (long, 0.2, thick), cover, 0.03)
        box("Book pages", (middle, -0.05, top + thick / 2), (long - 0.5, deep - 0.5, thick - 0.4), pages, 0.01)
        top += thick
    return top


def _tray(d, base, cut, skin):
    """Lay the rest of the lid on the books, open towards the camera, and return the height of its floor."""
    long, wall, rim, wide = d["tray_length"], d["wall"], d["lid_rim"], d["box_width"] + 2 * (d["lid_play"] + d["wall"])
    if not isclose(long + d["lid_length"], d["box_length"], abs_tol=0.7):
        raise ValueError("Both pieces must come from one lid")
    middle = base + rim / 2
    box("Tray floor", (cut - long / 2, 0, base + wall / 2), (long, wide, wall), skin, 0.03)
    box("Tray far rim", (cut - long + wall / 2, 0, middle), (wall, wide, rim), skin, 0.03)
    for side in (-1, 1):
        box("Tray side rim", (cut - long / 2, side * (wide - wall) / 2, middle), (long, wall, rim), skin, 0.03)
    return base + wall


def _check_fit(d, lid_end, foot, base):
    """Prove that the frame passes both walls, stays clear of the lid and rises above the rim."""
    out = (d["frame_width"] - d["box_width"]) / 2 - d["lid_play"] - d["wall"]
    if d["slit"] <= d["frame_thickness"] or out < 1:
        raise ValueError("The frame must slide into both slits and stick out on each side")
    gap = d["screen_distance"] - d["frame_thickness"] / 2 - lid_end
    if not 0 < gap < 0.6:
        raise ValueError("The lid must end just in front of the slits")
    if foot + d["frame_height"] < base + d["box_height"] + 0.5:
        raise ValueError("The frame must rise above the rim so that a child can pull it out")
    window = d["frame_width"] - 2 * d["frame_side"]
    if d["paper_width"] < window + 2 or d["paper_height"] < d["frame_height"]:
        raise ValueError("The paper must overlap the frame for the tape")
    if d["box_width"] - 2 * d["wall"] < window:
        raise ValueError("The box walls must leave the window free")
    print(f"Frame sticks out {out:.2f} cm beside each lid rim, lid ends {gap:.2f} cm in front of it")
    print(
        f"Frame top {foot + d['frame_height'] - base - d['box_height']:.2f} cm above the rim, window {window:.2f} cm wide"
    )


def _cast(start, target):
    """Return the first part and the place that a straight line from one point to another meets."""
    graph = bpy.context.evaluated_depsgraph_get()
    direction = (target - start).normalized()
    found, place, _, _, part, _ = bpy.context.scene.ray_cast(graph, start + direction * 0.01, direction)
    return (part if found else None), place


def _check_view(d, spots, screen):
    """Look over the back wall from both ends of the comfortable range and find every spot on the paper."""
    for height in d["eye_heights"]:
        eye = Vector((d["eye_distance"], 0, height))
        for spot in spots:
            part, _ = _cast(eye, spot + Vector((0.02, 0, 0)))
            if part != screen:
                raise ValueError(f"The eye at {height} cm must see the spot at {spot.z:.1f} cm")
    print(f"Eye {d['eye_distance']} cm behind the front sees all spots from {d['eye_heights']} cm above the table")


def assemble() -> None:
    """Check that the ray from each lens centre clears the front end and lands in the window of the screen."""
    d = dimensions()
    ink = material("Charcoal paper", (0.014, 0.018, 0.032), (18, 18, 18), 0.005)
    skin = material("Blue shoebox cardboard", (0.10, 0.36, 0.52), (7, 7, 7), 0.006)
    card = material("Brown cardboard", (0.65, 0.35, 0.133), (7, 42, 42), 0.02)
    paper = material("White paper", (0.92, 0.92, 0.86), (18, 18, 18), 0.004)
    yellow = material("Saffron", (1, 0.48, 0.008), (14, 14, 14), 0.01)
    desk = material("Pale cream tabletop", (0.70, 0.60, 0.44), (0.4, 10, 10), 0.008)
    box("Table", (0, 0, -1), (240, 200, 2), desk, 0)
    base = _books(d, d["base_books"], d["box_length"] / 2, 4)
    if not isclose(base + d["hole_in_box"], d["hole_height"], abs_tol=1e-5):
        raise ValueError("The books must lift the hole to 10 cm above the table")
    if not isclose(d["hole_in_box"], d["box_height"] / 2, abs_tol=1e-5):
        raise ValueError("Two diagonals cross at half the height of the end")
    face = _camera_box(d, base, (skin, ink))
    lid_end = _lid(d, base, skin)
    screen, foot = _screen(d, base, card, paper)
    _check_fit(d, lid_end, foot, base)
    hole = Vector((0, 0, d["hole_height"]))
    rim = [p for p in (face.matrix_world @ v.co for v in face.data.vertices) if (p.yz - hole.yz).length < 1]
    if not rim or not all(isclose((p.yz - hole.yz).length, d["hole_diameter"] / 2, abs_tol=1e-4) for p in rim):
        raise ValueError("Check the 2 mm opening in the middle of the front end")
    torch, lens, lamp, handle = _torch(d, ink, yellow)
    if d["heights"] != [5, 10, 15] or not 5 < d["extra_height"] < 15:
        raise ValueError("Match the three table entries and the free choice between them")
    low, middle, high = d["heights"]
    for count, height in ((2, low), (4, middle), (6, high)):
        if not isclose(sum(d["books"][:count]) + d["wall"] + d["handle_radius"], height, abs_tol=1e-5):
            raise ValueError("The books and the tray must lift the middle of the glass to the chosen height")
    shrink, spots = d["screen_distance"] / d["torch_distance"], []
    for height in (low, high, d["extra_height"], middle):
        torch.location = (-d["torch_distance"], 0, height)
        bpy.context.view_layer.update()
        centre = lens.matrix_world @ Vector((0, 0, max(v.co.z for v in lens.data.vertices)))
        if not (isclose(-centre.x, d["torch_distance"], abs_tol=0.05) and isclose(centre.z, height, abs_tol=1e-5)):
            raise ValueError("Measure the lens centre 30 cm in front of the hole at the chosen height")
        bottom = min(
            (obj.matrix_world @ v.co).z for obj in torch.children if obj.type == "MESH" for v in obj.data.vertices
        )
        if bottom <= 0:
            raise ValueError("The torch head hits the table")
        if (hole - centre).angle(Vector((1, 0, 0))) >= lamp.data.spot_size / 2:
            raise ValueError("The opening falls outside the torch beam")
        part, spot = _cast(centre, hole)
        wanted = hole.z - (height - hole.z) * shrink
        if part != screen or not isclose(spot.z, wanted, abs_tol=0.03):
            raise ValueError("The central ray must pass through the opening and meet the paper")
        # The edge of the glass draws the edge of the spot.
        edge = d["torch_radius"] * shrink + d["hole_diameter"] * (1 + shrink) / 2
        inside = spot.z - edge - foot - d["frame_bar"], base + d["box_height"] - spot.z - edge
        if spot.z - foot < d["frame_bar"] + 0.5 or min(inside) < 0:
            raise ValueError("The spot must stay in the window")
        spots.append(spot.copy())
        print(
            f"Lens {centre.z:.2f} cm: spot {spot.z:.2f} cm above table, {spot.z - foot:.2f} cm above the frame edge,"
            f" {2 * edge:.2f} cm wide, {min(inside):.2f} cm spare, torch clears table by {bottom:.2f} cm"
        )
    _check_view(d, spots, screen)
    cut = -d["torch_distance"] - d["head_length"]
    top = _tray(d, _books(d, d["books"][:4], cut - d["book_size"][0] / 2), cut, skin)
    ochre = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64,
        radius=d["handle_radius"] + 0.03,
        depth=1.6,
        rotation=(0, pi / 2, 0),
        location=(cut - 2.4, 0, d["hole_height"]),
    )
    bpy.context.object.data.materials.append(ochre)
    for side in (-1, 1):
        box("Tape on tray", (cut - 2.4, side * 2.2, top + 0.02), (1.6, 2.4, 0.04), ochre, 0)
    rest = min((handle.matrix_world @ v.co).z for v in handle.data.vertices)
    if not isclose(top, rest, abs_tol=0.01):
        raise ValueError("The handle must lie on the floor of the tray")
    print(f"Four books and tray: {top:.2f} cm, handle rests at {rest:.2f} cm; books under the camera: {base:.2f} cm")
    for side in (-1, 1):
        edge = side * d["paper_width"] / 2
        box("Tape on frame", (d["screen_distance"] + 0.06, edge, foot + 5.9), (0.02, 1.6, 11.2), ochre, 0)
    glow = material("Pale torch spot", (1, 0.80, 0.22), (1, 1, 1), 0, finish="plain")
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64,
        radius=d["torch_radius"] * shrink,
        depth=0.01,
        rotation=(0, pi / 2, 0),
        location=(d["screen_distance"] + 0.07, 0, d["hole_height"]),
    )
    bpy.context.object.data.materials.append(glow)
    light((-30, -40, 46), (0, 0, 10), 8200, 26)
    light((48, -22, 44), (12, 0, 9), 7600, 22)
