"""Assemble the tilted Galton board and check room for a marble between the caps.

Purpose: Reproduce the box lid, four staggered rows of pinned caps and five bins for the lab opening.
    Check the optional standing board with toothpick pegs and egg-carton cups from the craft page.
Scope: Use nominal dimensions in centimetres and treat the lid, book and cardboard as rigid for the fit check. Check openings in the smallest allowed lid.
    Egg-carton cups are modelled as smooth cone frustums at the narrowest and widest assumed spacing.
Usage: Run make model galton-board or make render galton-board at the repository root.
Outputs: Provide the Blender scene and report cap clearance, clearance with loose pins, the gap above the dividers, bin width and the nominal incline.
    Report the lean, peg gap, fan channels, cup landing, cup height and footprint of the standing board.
Failure: Raise an error if the assembled openings cannot admit the marble or if a split pin does not fit.
    Raise an error if a bead could skip a toothpick row, miss an end cup or overflow the tray.
Used by: The shared Blender studio when it prepares the proof and publication artwork; physical rolling and exit frequencies require a bench trial.
"""

from itertools import pairwise
from math import asin, atan, atan2, cos, degrees, dist, pi, sin

import bpy
from geometry import mesh_bounds, mesh_object
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


class _Face:
    """Map positions on the front of the leaning standing board to world coordinates."""

    def __init__(self, d: dict, origin: Vector) -> None:
        run, rise = d["fin_legs"]
        self.angle = atan2(rise, run)
        self.up = Vector((0, -cos(self.angle), sin(self.angle)))
        self.out = Vector((0, sin(self.angle), cos(self.angle)))
        self.origin, self.length, self.thickness = origin, d["board_length"], d["board_thickness"]

    def point(self, across: float, down: float, lift: float = 0.0) -> Vector:
        """Return a point measured across from the centre line and down from the top edge."""
        return (
            self.origin + Vector((across, 0, 0)) + self.up * (self.length - down) + self.out * (self.thickness + lift)
        )

    def place(self, part: bpy.types.Object, centre: Vector, turn: float = 0.0) -> bpy.types.Object:
        """Lay a part flat on the face, turned within the face plane."""
        part.matrix_world = (
            Matrix.Translation(centre) @ Matrix.Rotation(-self.angle, 4, "X") @ Matrix.Rotation(turn, 4, "Z")
        )
        return part


def _standing_frame(d: dict, face: _Face, surface: bpy.types.Material) -> list:
    """Build the face, the two right-triangle fins behind it and its two side rims."""
    width, length, thickness = d["board_width"], d["board_length"], d["board_thickness"]
    run, rise = d["fin_legs"]
    parts = [
        face.place(
            box("Standing face", (0, 0, 0), (width, length, thickness), surface, 0),
            face.point(0, length / 2, -thickness / 2),
        )
    ]
    for side in (-1, 1):
        x = face.origin.x + side * (width / 2 - thickness / 2)
        y0 = face.origin.y
        vertices = [
            (x + dx, y, z)
            for dx in (-thickness / 2, thickness / 2)
            for y, z in ((y0, 0), (y0 - run, 0), (y0 - run, rise))
        ]
        faces = [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]
        parts.append(mesh_object("Standing fin", vertices, faces, surface))
        rim = box("Standing side rim", (0, 0, 0), (d["rim_thickness"], d["cup_line"], d["rim_height"]), surface, 0)
        across = side * (width / 2 - d["rim_thickness"] / 2)
        parts.append(face.place(rim, face.point(across, d["cup_line"] / 2, d["rim_height"] / 2)))
    return parts


def _toothpicks(d: dict, face: _Face, surface: bpy.types.Material) -> list:
    """Push the snipped toothpicks through the template dots so that each sticks out at the back."""
    pitch, used = d["peg_pitch"], d["toothpick_length"] - 2 * d["toothpick_snip"]
    front = used - d["board_thickness"] - d["toothpick_back"]
    pegs = []
    for row in range(d["rows"]):
        for col in range(row + 1):
            centre = face.point((col - row / 2) * pitch, d["peg_first_row"] + row * pitch, front - used / 2)
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=12,
                radius=d["toothpick_diameter"] / 2,
                depth=used,
                location=centre,
                rotation=(-face.angle, 0, 0),
            )
            pegs.append(bpy.context.object)
            pegs[-1].name = f"Toothpick {row + 1}.{col + 1}"
            pegs[-1].data.materials.append(surface)
    return pegs


def _fan(d: dict, face: _Face, cup_pitch: float, surface: bpy.types.Material) -> list:
    """Run four divider strips from under the bottom toothpicks to the walls between the cups."""
    top = d["peg_first_row"] + (d["rows"] - 1) * d["peg_pitch"] + d["toothpick_diameter"] / 2
    dividers = []
    for col in range(d["rows"]):
        start, end = (col - (d["rows"] - 1) / 2) * d["peg_pitch"], (col - (d["rows"] - 1) / 2) * cup_pitch
        reach = Vector((end - start, d["cup_line"] - top))
        if reach.length > d["divider_strip"]:
            raise ValueError(
                f"A fan divider needs {reach.length:.2f} cm, longer than the {d['divider_strip']} cm strip"
            )
        strip = box("Fan divider", (0, 0, 0), (d["divider_thickness"], reach.length, d["rim_height"]), surface, 0)
        centre = face.point((start + end) / 2, (top + d["cup_line"]) / 2, d["rim_height"] / 2)
        dividers.append(face.place(strip, centre, -atan2(reach.x, reach.y)))
    return dividers


def _cups(d: dict, face: _Face, cup_pitch: float, surface: bpy.types.Material) -> tuple[list, float]:
    """Tape a row of five egg-carton cups below the fan with each back wall flat on the face."""
    base, top, depth = d["cup_base_diameter"] / 2, (cup_pitch - d["cup_web"]) / 2, d["cup_depth"]
    flare = atan((top - base) / depth)
    axis = face.up * cos(flare) + face.out * sin(flare)
    outward = face.out * cos(flare) - face.up * sin(flare)
    cups = []
    for col in range(d["rows"] + 1):
        rim_back = face.point((col - d["rows"] / 2) * cup_pitch, d["cup_line"])
        centre = rim_back - axis * (depth / 2) + outward * top
        bpy.ops.mesh.primitive_cone_add(
            vertices=32,
            radius1=base,
            radius2=top,
            depth=depth,
            location=centre,
            rotation=(pi / 2 - face.angle - flare, 0, 0),
        )
        cups.append(bpy.context.object)
        cups[-1].name = f"Egg-carton cup {col + 1}"
        cups[-1].data.materials.append(surface)
    return cups, top


def _face_xy(face: _Face, part: bpy.types.Object) -> tuple[float, float]:
    """Project a part's centre onto the face plane as across and up-the-face coordinates."""
    offset = part.matrix_world.translation - face.origin
    return offset.x, offset.dot(face.up)


def _check_pegs(d: dict, face: _Face, pegs: list) -> float:
    """Require room for a bead between toothpicks and a strike on the row below after every peg."""
    gap = min(dist(_face_xy(face, a), _face_xy(face, b)) for i, a in enumerate(pegs) for b in pegs[i + 1 :])
    gap -= d["toothpick_diameter"]
    strike = 2 * (d["bead_diameter"] + d["toothpick_diameter"])
    if gap <= d["bead_diameter"]:
        raise ValueError(f"Toothpick gap {gap:.2f} cm cannot pass a {d['bead_diameter']:g} cm bead")
    if d["peg_pitch"] >= strike:
        raise ValueError(f"Toothpick pitch {d['peg_pitch']:g} cm lets a bead skip a row; keep it below {strike:g} cm")
    used = d["toothpick_length"] - 2 * d["toothpick_snip"]
    if used - d["board_thickness"] - d["toothpick_back"] <= 2 * d["bead_diameter"] or d["toothpick_back"] <= 0:
        raise ValueError("Each toothpick must pass through the face and stand well above the bead")
    if d["peg_start_lead"] - d["toothpick_diameter"] / 2 < d["bead_diameter"]:
        raise ValueError("The start mark must leave room for the bead above the first toothpick")
    return gap


def _check_cups(d: dict, face: _Face, cup_pitch: float, parts: dict) -> dict:
    """Measure fan channels, the end-cup landing, cup height, capacity and footprint for one cup spacing."""
    width, pitch, bead = d["board_width"], d["peg_pitch"], d["bead_diameter"]
    inside = width / 2 - d["rim_thickness"]
    channel = min(pitch, cup_pitch) - d["divider_thickness"]
    outer = inside - (d["rows"] - 1) / 2 * pitch - d["divider_thickness"] / 2
    landing = abs(inside - bead / 2 - d["rows"] / 2 * cup_pitch)
    lowest = min(mesh_bounds(cup)[2][0] for cup in parts["cups"]) - face.origin.z
    base, top, depth = d["cup_base_diameter"] / 2, parts["top"], d["cup_depth"]
    holds = pi * depth / 3 * (base**2 + base * top + top**2) * d["bead_packing"] / (pi * bead**3 / 6)
    bounds = [mesh_bounds(part) for part in parts["all"]]
    footprint = (
        max(b[0][1] for b in bounds) - min(b[0][0] for b in bounds),
        max(b[1][1] for b in bounds) - min(b[1][0] for b in bounds),
    )
    if min(channel, outer) <= bead or landing >= top or lowest < 0:
        raise ValueError(
            f"{cup_pitch:g} cm cups: a bead could stick in the fan, miss an end cup or the cups hit the tray"
        )
    if holds < d["beads"] / 2 or any(f > t for f, t in zip(footprint, d["tray_inside"], strict=True)):
        raise ValueError(f"{cup_pitch:g} cm cups: a cup holds too few beads or the stand does not fit the tray")
    return {"channel": channel, "margin": top - landing, "lowest": lowest, "holds": holds, "footprint": footprint}


def _standing_boards(d: dict) -> None:
    """Check the standing toothpick board for each cup spacing, then hide it from the render."""
    surface = material("Standing board card", (0.78, 0.63, 0.42), (10, 8, 24), 0.016)
    for index, cup_pitch in enumerate(d["cup_pitches"]):
        face = _Face(d, Vector((70 + 40 * index, 0, 0)))
        pegs = _toothpicks(d, face, surface)
        cups, top = _cups(d, face, cup_pitch, surface)
        parts = [*_standing_frame(d, face, surface), *pegs, *_fan(d, face, cup_pitch, surface), *cups]
        bpy.context.view_layer.update()
        gap = _check_pegs(d, face, pegs)
        fin = Vector(d["fin_legs"]).length
        if not 0 <= fin - d["board_length"] < 0.5:
            raise ValueError(f"The {fin:.2f} cm fin edge must carry the whole {d['board_length']} cm face")
        result = _check_cups(d, face, cup_pitch, {"cups": cups, "top": top, "all": parts})
        print(
            f"Standing fit ({cup_pitch:g} cm cups): {degrees(face.angle):.1f}° lean on {fin:.2f} cm fin edges, "
            f"toothpick gap {gap:.2f} cm under the {2 * (d['bead_diameter'] + d['toothpick_diameter']):g} cm strike limit, "
            f"narrowest channel {result['channel']:.2f} cm, end-cup landing margin {result['margin']:.2f} cm, "
            f"cups {result['lowest']:.2f} cm above the tray, about {result['holds']:.0f} beads per cup, "
            f"footprint {result['footprint'][0]:.1f} × {result['footprint'][1]:.1f} cm"
        )
        for part in parts:
            part.hide_render = True
            part.hide_set(True)


def _open_cap(name: str, base: tuple, d: dict, surface: bpy.types.Material) -> bpy.types.Object:
    """Stand a bottle cap on its flat side with the opening up."""
    sides, outer, inner, height = 40, d["cap_diameter"] / 2, d["cap_diameter"] / 2 - d["cap_wall"], d["cap_height"]
    rings = ((outer, 0), (outer, height), (inner, height), (inner, d["cap_wall"]))
    vertices = [(r * cos(2 * pi * i / sides), r * sin(2 * pi * i / sides), z) for r, z in rings for i in range(sides)]
    faces: list[tuple[int, ...]] = [
        (k * sides + i, k * sides + (i + 1) % sides, (k + 1) * sides + (i + 1) % sides, (k + 1) * sides + i)
        for k in range(3)
        for i in range(sides)
    ]
    faces += [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    part = mesh_object(name, vertices, faces, surface)
    part.location = base
    return part


def _lid(d: dict, surface: bpy.types.Material) -> list:
    """Open the box lid upwards: one floor with a wall on all four edges. The lower wall stands at y = 0."""
    (width, length), wall, thin = d["lid_inside"], d["lid_wall"], d["lid_card"]
    parts = [box("Lid floor", (0, length / 2, thin / 2), (width + 2 * thin, length + 2 * thin, thin), surface, 0.02)]
    for side in (-1, 1):
        centre = (side * (width + thin) / 2, length / 2, wall / 2)
        parts.append(box("Lid side wall", centre, (thin, length + 2 * thin, wall), surface, 0.02))
        across = (0, length / 2 + side * (length + thin) / 2, wall / 2)
        parts.append(box("Lid end wall", across, (width, thin, wall), surface, 0.02))
    return parts


def _template(d: dict, surface: bpy.types.Material) -> bpy.types.Object:
    """Lay the cut-out paper on the lid floor, one divider square above the lower wall."""
    outline, z = [tuple(point) for point in d["template_outline"]], d["lid_card"] + 0.02
    if max(x for x, _ in outline) > d["lid_inside_min"][0] / 2:
        raise ValueError("The template must fit between the side walls of the smallest lid")
    vertices = [(x, d["fin_square"] + y, z) for x, y in [*outline, *((-x, y) for x, y in reversed(outline))]]
    return mesh_object("Paper template", vertices, [tuple(range(len(vertices)))], surface)


def _dividers(d: dict, surface: bpy.types.Material) -> tuple[list, list]:
    """Glue four folded fins from the lower wall to the template, one below each cap of the last row."""
    long, foot, thin, floor = d["fin_square"], d["fin_foot"], d["fin_card"], d["lid_card"]
    if 2 * (d["fin_height"] + foot) != long:
        raise ValueError("Two fin sides and two feet must use the whole square")
    fins, feet = [], []
    for col in range(d["rows"]):
        x = (col - (d["rows"] - 1) / 2) * d["pitch"]
        size = (2 * thin, long, d["fin_height"])
        fins.append(box("Double fin", (x, long / 2, floor + d["fin_height"] / 2), size, surface, 0))
        for side in (-1, 1):
            at = (x + side * (thin + foot / 2), long / 2, floor + thin / 2)
            feet.append(box("Fin foot", at, (foot, long, thin), surface, 0))
    return fins, feet


def _pinned_caps(d: dict, plastic: bpy.types.Material, brass: bpy.types.Material) -> tuple[list, list]:
    """Stand the caps on the template circles and set a split-pin head in each."""
    caps, heads, floor = [], [], d["lid_card"]
    legs = d["pin_length"] - floor - d["cap_wall"]
    if legs < 1 or 2 * legs >= d["pitch"] or d["pin_head"] >= d["cap_diameter"] - 2 * d["cap_wall"]:
        raise ValueError("The pin needs 1 cm to spread, must clear its neighbour and must fit inside the cap")
    for row in range(d["rows"]):
        for col in range(row + 1):
            x = (col - row / 2) * d["pitch"]
            y = d["fin_square"] + d["last_row"] + (d["rows"] - 1 - row) * d["pitch"]
            caps.append(_open_cap(f"Cap {row + 1}.{col + 1}", (x, y, floor), d, plastic))
            bpy.ops.mesh.primitive_uv_sphere_add(
                segments=20, ring_count=10, radius=d["pin_head"] / 2, location=(x, y, floor + d["cap_wall"])
            )
            head = bpy.context.object
            head.name, head.scale.z = "Split-pin head", 0.35
            head.data.materials.append(brass)
            heads.append(head)
    return caps, heads


def _check_openings(d: dict, caps: list, fins: list) -> str:
    """Measure every opening for the marble in the smallest lid, with the caps shifted by their play."""
    marble, radius = d["ball_diameter"], d["cap_diameter"] / 2
    gap = min(dist(a.location.xy, b.location.xy) for i, a in enumerate(caps) for b in caps[i + 1 :]) - 2 * radius
    shifted = gap - 2 * d["cap_play"]
    edge = d["lid_inside_min"][0] / 2
    beside = edge - max(cap.location.x for cap in caps) - radius
    walls = [-edge, *(fin.location.x for fin in fins), edge]
    narrowest = min(b - a for a, b in pairwise(walls)) - 2 * d["fin_card"]
    slip = min(cap.location.y for cap in caps) - radius - d["fin_square"]
    lead = d["lid_inside_min"][1] - max(cap.location.y for cap in caps) - d["start_lead"]
    if min(shifted, beside, narrowest) <= marble or min(d["fin_height"], d["lid_wall"]) <= marble:
        raise ValueError(f"A {marble:g} cm marble does not fit an opening or can climb over a wall")
    if slip >= marble:
        raise ValueError(f"A {marble:g} cm marble can cross between bins through a {slip:.2f} cm gap")
    if min(lead, d["start_lead"] - radius) < marble / 2 + 0.5:
        raise ValueError("The launch mark must leave room for the marble and a fingertip")
    return (
        f"cap gap {gap:.2f} cm, {shifted:.2f} cm with loose pins, {beside:.2f} cm beside the outer caps, "
        f"bins at least {narrowest:.2f} cm wide, {slip:.2f} cm between caps and dividers, "
        f"start {lead:.1f} cm below the top wall"
    )


def assemble() -> None:
    """Pin the caps in the box lid, glue in the dividers, measure the openings and tilt the lid onto a book."""
    d = dimensions()
    width, length = d["lid_inside"]
    floor, marble = d["lid_card"], d["ball_diameter"]
    cardboard = material("Warm cream cardboard", (0.78, 0.63, 0.42), (10, 8, 24), 0.016)
    teal = material("Teal bottle caps", (0.02, 0.46, 0.49), (22, 22, 3), 0.007)
    gold = material("Amber marble", (0.96, 0.38, 0.035), (9, 9, 9), 0.004, 0.23)
    card = material("Pale thin card", (0.88, 0.76, 0.55), (10, 8, 24), 0.012)
    sheet = material("White paper template", (0.93, 0.93, 0.90), (9, 9, 9), 0.004)
    brass = material("Brass split pins", (0.80, 0.56, 0.18), (9, 9, 9), 0.004, 0.3)
    caps, heads = _pinned_caps(d, teal, brass)
    fins, feet = _dividers(d, card)
    board = [*_lid(d, cardboard), _template(d, sheet), *caps, *heads, *fins, *feet]
    bpy.context.view_layer.update()
    openings = _check_openings(d, caps, fins)
    start_y = max(cap.location.y for cap in caps) + d["start_lead"]
    ink = material("Start ink", (0.15, 0.17, 0.13), (21, 21, 16), 0.001)
    board.append(box("Launch mark", (0, start_y, floor + 0.03), (1.6, 0.11, 0.01), ink, 0.004))
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=24, ring_count=12, radius=marble / 2, location=(0, start_y, floor + marble / 2)
    )
    ball = bpy.context.object
    ball.name = "Marble at launch"
    ball.data.materials.append(gold)
    board.append(ball)

    # Rotate about the lower edge. The front edge of the book carries the floor of the lid.
    book_depth, carried = 11.0, length - 5
    angle = asin(d["book_height"] / carried)
    transform = Matrix.Rotation(angle, 4, "X")
    bpy.context.view_layer.update()
    for part in board:
        part.matrix_world = Matrix.Translation((0, -length / 2, 0)) @ transform @ part.matrix_world
    linen = material("Book jacket", (0.68, 0.15, 0.07), (21, 21, 21), 0.016)
    paper = material("Book pages", (0.90, 0.81, 0.67), (2, 2, 22), 0.013)
    book_y = carried * cos(angle) - length / 2 + book_depth / 2
    pages = (width - 5, book_depth - 0.28, d["book_height"] - 0.25)
    box("Book pages", (0, book_y, d["book_height"] / 2), pages, paper, 0.09)
    for z in (0.10, d["book_height"] - 0.10):
        box("Book cover", (0, book_y, z), (width - 4.5, book_depth, 0.20), linen, 0.065)
    table = material("Painted pale worktop", (0.61, 0.74, 0.65), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (180, 160, 2), table, 0.22)
    light((-29, -7, 38), (0, 0, 2), 17000, 25)
    light((24, 21, 34), (0, 0, 2), 7000, 28)
    print(
        f"Galton fit: {len(caps)} pinned caps for a {d['ball_smallest']:g} to {marble:g} cm marble, "
        f"{openings}, {degrees(angle):.1f}° incline"
    )
    _standing_boards(d)
