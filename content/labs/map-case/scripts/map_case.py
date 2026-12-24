"""Assemble the flat and crumpled clear map sleeves and fit their droplets.

Purpose: Give the map legibility experiment an editable model with one map that fits either sleeve.
Scope: Dimensions are nominal centimetres. The film creases and each drop shape describe one admissible
    layout. The model establishes fit and placement, and it has no readability or water-resistance test.
Usage: Run make model map-case or make render map-case from the repository root.
Outputs: Add the filled smooth sleeve on a tray and the empty crumpled one on a cloth to the studio scene.
Failure: Insufficient film overlap, map interference or missing droplet contact stops generation.
Used by: The illustrated standalone lab and publication overview artwork.
"""

from math import cos, hypot, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

#: Ends of the straight folds left in the crumpled film, in centimetres from its middle.
FOLDS = [
    ((-11, 3), (-6.5, 5)),
    ((-6.5, 5), (-1, 8)),
    ((-6.5, 5), (-3.5, -1.5)),
    ((-3.5, -1.5), (-6, -8)),
    ((-3.5, -1.5), (3.2, -4.2)),
    ((3.2, -4.2), (5.5, -8)),
    ((3.2, -4.2), (3.5, 5.2)),
    ((3.5, 5.2), (1.5, 8)),
    ((3.5, 5.2), (11, 2.2)),
    ((3.2, -4.2), (11, -3.2)),
]


def _ridge(x, y):
    """Rise of the film from 0 beside a fold to 1 on its crest."""
    nearest = 9.0
    for (ax, ay), (bx, by) in FOLDS:
        dx, dy = bx - ax, by - ay
        along = max(0, min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)))
        nearest = min(nearest, hypot(x - ax - along * dx, y - ay - along * dy))
    return max(0, 1 - nearest / 0.5)


def _stroke(name, paths, radius, finish):
    """Trace routes and symbol outlines slightly above the paper surface."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    curve.use_fill_caps = True
    for coords, closed in paths:
        trail = curve.splines.new("POLY")
        trail.points.add(len(coords) - 1)
        for node, pos in zip(trail.points, coords):
            node.co = (*pos, 1)
        trail.use_cyclic_u = closed
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _film(d, center, rumple, finish, crease_finish):
    """Make a single clear sheet with straight folds that flatten towards the welds."""
    w, h = d["sleeve_width"], d["sleeve_depth"]
    base = d["film_thickness"] + d["paper_thickness"] + d["air_gap"]
    steps = 110
    vertices = []
    for i in range(steps + 1):
        for j in range(steps + 1):
            x, y = w * (i / steps - 0.5), h * (j / steps - 0.5)
            margin = min(w / 2 - abs(x), h / 2 - abs(y))
            offset = rumple * min(1, margin / 1.5) * _ridge(x, y)
            vertices.append((center + x, y, base + offset))
    faces = []
    row = steps + 1
    for i in range(steps):
        for j in range(steps):
            a = i * row + j
            faces.extend(((a, a + row, a + row + 1), (a, a + row + 1, a + 1)))
    mesh = bpy.data.meshes.new("Sleeve panel")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    mesh.materials.append(crease_finish)
    # Highlight the steeper faces of each fold, where rubbed plastic looks duller.
    for face in mesh.polygons:
        if face.normal.z < 0.94:
            face.material_index = 1
    film = bpy.data.objects.new("Repeatedly folded film" if rumple else "Flat film", mesh)
    bpy.context.collection.objects.link(film)
    return film


def _drop(film, center, radius, height, finish):
    """Set a domed droplet on the measured film surface over the top line of a symbol."""
    segments = 32
    rings = 9
    x0, y0 = center

    def panel_z(x, y):
        """Read the exact triangle crossed by a vertical ray under the droplet."""
        hit, contact, _, _ = film.ray_cast(Vector((x, y, 4)), Vector((0, 0, -1)))
        if not hit:
            raise ValueError("A drop must remain inside the sleeve")
        return contact.z

    verts = []
    for ring in range(rings):
        scale = (ring + 1) / rings
        for i in range(segments):
            phi = i * tau / segments
            x, y = x0 + radius * scale * cos(phi), y0 + radius * scale * sin(phi)
            z = panel_z(x, y) + height * (1 - scale**2) ** 0.66
            verts.append((x, y, z))
    crown = len(verts)
    verts.append((x0, y0, panel_z(x0, y0) + height))
    faces = [(crown, i, (i + 1) % segments) for i in range(segments)]
    faces.extend(
        (
            ri * segments + i,
            (ri + 1) * segments + i,
            (ri + 1) * segments + (i + 1) % segments,
            ri * segments + (i + 1) % segments,
        )
        for ri in range(rings - 1)
        for i in range(segments)
    )
    faces.append(tuple((rings - 1) * segments + i for i in reversed(range(segments))))
    mesh = bpy.data.meshes.new("Water drop cap")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new("Water drop over target", mesh)
    bpy.context.collection.objects.link(obj)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) < segments
    return panel_z(x0, y0)


def assemble() -> None:
    """Check the map and six drops in both sleeves, then leave the single map in the smooth one."""
    d = dimensions()
    table = material("Warm white laminate", (0.70, 0.56, 0.40), (10, 10, 10), 0.009)
    tray = material("Deep teal tray", (0.07, 0.27, 0.30), (8, 8, 12), 0.014)
    paper = material("Ivory map paper", (0.88, 0.74, 0.42), (18, 19, 20), 0.006)
    line = material("Indigo route marker", (0.034, 0.14, 0.31), (15, 15, 15), 0.006)
    ink = material("Warm red symbol ink", (0.50, 0.060, 0.032), (15, 15, 15), 0.006)
    seam = material("Translucent sleeve seam", (0.62, 0.82, 0.84), (18, 18, 18), 0.009, 0.35)
    film_finish = material("Clear sleeve surface", (0.83, 0.94, 0.96), (11, 12, 12), 0.004, 0.16)
    tree = film_finish.node_tree
    look = tree.nodes.new("ShaderNodeMixShader")
    look.inputs[0].default_value = 0.93
    tree.links.new(tree.nodes["Principled BSDF"].outputs[0], look.inputs[1])
    tree.links.new(tree.nodes.new("ShaderNodeBsdfTransparent").outputs[0], look.inputs[2])
    tree.links.new(look.outputs[0], tree.nodes["Material Output"].inputs["Surface"])
    crease_finish = film_finish.copy()
    crease_finish.name = "Creased sleeve sheen"
    crease_finish.node_tree.nodes[look.name].inputs[0].default_value = 0.25
    cloth = material("Apricot tea towel", (0.72, 0.27, 0.07), (16, 18, 17), 0.03)
    water = material("Clear drop", (0.95, 0.99, 1), (2, 2, 2), 0.0004, 0.12)
    shader = water.node_tree.nodes["Principled BSDF"]
    shader.inputs["Transmission Weight"].default_value = 1.0
    shader.inputs["IOR"].default_value = 1.333

    map_w, map_h = d["map_width"], d["map_depth"]
    sleeve_w, sleeve_h = d["sleeve_width"], d["sleeve_depth"]
    paper_z, foil = d["paper_thickness"], d["film_thickness"]
    offset = d["gallery_offset"]
    route = [(-8.1, -3.4), (-5.1, 0.7), (-2.0, 2.8), (1.7, 0.35), (5.0, 3.2), (8.2, 1.3)]
    landmarks = [
        [(0.48 * cos(i * tau / 24), 0.48 * sin(i * tau / 24)) for i in range(24)],
        [(-0.45, -0.43), (-0.45, 0.43), (0.45, 0.43), (0.45, -0.43)],
        [(0, 0.55), (-0.5, -0.43), (0.5, -0.43)],
        [(-0.53, 0), (0, 0.53), (0.53, 0), (0, -0.53)],
        [(-0.54, 0), (-0.27, 0.47), (0.27, 0.47), (0.54, 0), (0.27, -0.47), (-0.27, -0.47)],
        [
            (0, 0.59),
            (-0.15, 0.14),
            (-0.58, 0.14),
            (-0.23, -0.12),
            (-0.35, -0.54),
            (0, -0.26),
            (0.35, -0.54),
            (0.23, -0.12),
            (0.58, 0.14),
            (0.15, 0.14),
        ],
    ]
    for centre, rumple in ((-offset, 0), (offset, d["crease_height"])):
        before = set(bpy.data.objects)
        page = box("A5 route page", (centre, 0, foil + paper_z / 2), (map_w, map_h, paper_z), paper, 0.005)
        z = foil + paper_z
        _stroke("Drawn route", [([(centre + x, y, z) for x, y in route], False)], 0.12, line)
        targets = [
            ([(centre + x + dx, y + dy, z + 0.005) for dx, dy in symbol], True)
            for (x, y), symbol in zip(route, landmarks)
        ]
        _stroke("Six geometric checkpoints", targets, 0.13, ink)
        box("Flat sleeve underside", (centre, 0, foil / 2), (sleeve_w, sleeve_h, foil), seam, 0.007)
        film = _film(d, centre, rumple, film_finish, crease_finish)
        for side in (-1, 1):
            y = side * (sleeve_h - 0.24) / 2
            box("Sleeve weld", (centre, y, (z + d["air_gap"]) / 2), (sleeve_w, 0.24, z + d["air_gap"]), seam, 0.022)
        box(
            "Closed end opposite the opening",
            (centre + (sleeve_w - 0.24) / 2, 0, (z + d["air_gap"]) / 2),
            (0.24, sleeve_h, z + d["air_gap"]),
            seam,
            0.022,
        )

        bpy.context.view_layer.update()
        bounds = [page.matrix_world @ v.co for v in page.data.vertices]
        requested = (sleeve_w - map_w) / 2
        margin = min(v.co.x for v in film.data.vertices)
        side_margin = min(v.x for v in bounds) - margin
        min_air = min(v.co.z for v in film.data.vertices) - max(v.z for v in bounds)
        if not isclose(side_margin, requested, abs_tol=0.001) or side_margin <= 0.24 or min_air <= 0.085:
            raise ValueError("Paper or markings touch the panel or run into the sleeve seam")
        seats = [
            _drop(film, (centre + x, y + max(dy for _, dy in symbol)), d["drop_radius"], d["drop_height"], water)
            for (x, y), symbol in zip(route, landmarks)
        ]
        if min(seats) < z + min_air - 0.001:
            raise ValueError("Every drop must sit on the outside of its sleeve")
        print(
            f"Sleeve fit: {side_margin:.2f} cm side margin, {min_air:.3f} cm paper clearance, {len(seats)} aligned drops"
        )
        if rumple:
            # Only one map exists. The crumpled sleeve waits empty on the cloth beside the tray.
            for obj in set(bpy.data.objects) - before:
                if obj.name.startswith(("A5 route", "Drawn route", "Six geometric", "Water drop")):
                    bpy.data.objects.remove(obj)
                else:
                    obj.location.z -= 0.3

    box("Folded tea towel", (offset + 0.6, 0, -0.45), (25, 19, 0.24), cloth, 0.10)
    box("Shallow tray floor", (-offset - 0.6, 0, -0.28), (26.5, 20, 0.56), tray, 0.25)
    for side in (-1, 1):
        box("Long tray rim", (-offset - 0.6, side * 9.65, 0.41), (26.5, 0.7, 1.08), tray, 0.31)
        box("Short tray rim", (-offset - 0.6 + side * 12.9, 0, 0.41), (0.7, 19.8, 1.08), tray, 0.31)
    box("Table", (0, 0, -1.32), (145, 105, 1.5), table, 0.20)
    light((-23, -15, 34), (0, 0, 0), 18000, 25)
    light((25, 16, 29), (0, 0, 0), 12500, 23)
