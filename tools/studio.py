"""Provide a shared tabletop studio for the workshop models.

Purpose: Give every lab a consistent physical scale, lighting baseline and local render output.
Scope: Blender runs this module in an isolated copy of the lab. A selected model supplies the parts and fit checks.
    YAML controls camera framing. Dimensions come from the same prepared geometry used to generate the print illustrations. One
    scene unit is one centimetre.
Usage: Use make model or make render followed by the lab name at the repository root.
Outputs: Write out/model.blend and, with --render, out/lab.png. Add --preview for out/preview.png. The saved scene resolves its
    image path relative to the model so that it can be moved.
Failure: Propagate geometry, setup and rendering errors to the build command.
Used by: tools/build.py, lab models in content/labs/<slug>/scripts/ and chapter compositions in tools/scenes/.
    Requires Blender's bundled Python.
"""

import json
import os
import re
import runpy
import sys
from math import hypot, pi, sin
from pathlib import Path
from random import Random
from typing import NamedTuple

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


class Finish(NamedTuple):
    """Describe how light meets one kind of material, independent of its colour."""

    #: Roughness used when the lab gives none.
    roughness: float
    #: Share of the colour that varies over the fine grain.
    mottle: float
    #: Share of the colour that drifts over several centimetres.
    drift: float
    #: Multiplier for the relief height given by the lab.
    relief: float
    #: Weight of a thin clear layer such as glaze, varnish or tape film.
    coat: float = 0
    #: Weight of the soft edge glow of loose fibres.
    sheen: float = 0
    #: Radius in centimetres that softens the light on a cut or moulded edge.
    edge: float = 0.02
    #: Metallic share of the surface.
    metal: float = 0
    #: Pattern laid over the grain.
    pattern: str = ""
    #: Weight and depth in centimetres of light scattered below the surface.
    depth: tuple[float, float] = (0, 0.1)


FINISHES = {
    "plain": Finish(0.55, 0.05, 0.05, 0.5),
    "cardboard": Finish(0.82, 0.13, 0.08, 0.8, edge=0.008, pattern="fibre"),
    "paper": Finish(0.8, 0.04, 0.03, 0.5, edge=0.006),
    "wood": Finish(0.5, 0.17, 0.1, 0.7, coat=0.12, edge=0.035, pattern="wood"),
    "tabletop": Finish(0.42, 0.09, 0.08, 0.3, coat=0.04, edge=0.1, pattern="wood"),
    "ceramic": Finish(0.16, 0.012, 0.02, 0.15, coat=0.5, edge=0.06, depth=(0.12, 0.15)),
    "plastic": Finish(0.34, 0.015, 0.02, 0.18, edge=0.04),
    "metal": Finish(0.3, 0.05, 0.04, 0.35, edge=0.025, metal=0.85),
    "foil": Finish(0.24, 0.03, 0.03, 0.8, edge=0, metal=0.9, pattern="crumple"),
    "glass": Finish(0.05, 0, 0, 0, coat=0.3, edge=0.03),
    "rubber": Finish(0.55, 0.04, 0.04, 0.4, edge=0.05),
    "string": Finish(0.85, 0.16, 0.05, 1, sheen=0.1, edge=0, pattern="twist"),
    "tape": Finish(0.42, 0.03, 0.05, 0.5, coat=0.12, edge=0.004),
    "fabric": Finish(0.9, 0.09, 0.06, 0.8, sheen=0.06, edge=0.03, pattern="weave"),
    "clay": Finish(0.62, 0.05, 0.06, 0.8, edge=0.06, depth=(0.08, 0.1)),
    "food": Finish(0.45, 0.1, 0.12, 0.7, coat=0.08, edge=0.05, depth=(0.15, 0.2)),
    "leaf": Finish(0.42, 0.12, 0.14, 0.3, coat=0.1, edge=0, pattern="leaf"),
    "peel": Finish(0.36, 0.1, 0.12, 0.7, coat=0.12, edge=0.05, pattern="pits", depth=(0.15, 0.2)),
    "skin": Finish(0.5, 0.03, 0.04, 0.3, edge=0.05, depth=(0.15, 0.2)),
    "water": Finish(0.06, 0, 0, 0.2, edge=0),
    "ink": Finish(0.7, 0.05, 0, 0.3, edge=0),
    "foam": Finish(0.88, 0.07, 0.03, 1, edge=0.05, depth=(0.1, 0.1)),
    "stone": Finish(0.6, 0.14, 0.12, 0.7, edge=0.05),
    "ground": Finish(0.92, 0.3, 0.2, 1, edge=0),
}

# The head noun comes last in an English name, so the last listed word decides: a paper straw is paper.
FINISH_WORDS = {
    "cardboard": "card cards cardboard cardstock carton kraft corrugated shoebox boxboard paperboard board pulp "
    "parcel cereal roll",
    "paper": "paper sheet page pages envelope tissue label map napkin sticker notebook book worksheet copy newspaper "
    "letter print drawing sketch parchment receipt backdrop",
    "wood": "wood wooden timber maple beech birch oak ash pine cedar walnut bamboo skewer toothpick stick sticks "
    "dowel plywood matchstick bark cork floorboard floorboards twig branch ruler",
    "ceramic": "ceramic china porcelain glaze glazed enamel earthenware tile",
    "plastic": "plastic pet abs acrylic polypropylene polyethylene laminate lacquer cap caps lid straw bottle basin "
    "bucket marker pen housing casing case toy film bead beads button counter balloon syringe syringes tubing "
    "insulation insulated vinyl pipette bag tray bowl cup cups tub dish funnel switch handle knob hose lead leads "
    "ball wire magnet",
    "metal": "metal steel aluminium aluminum brass copper iron tin nickel silver chrome zinc coin pin pins nail "
    "screw spring paperclip tinplate stainless galvanised anodised needle washer staple",
    "foil": "foil",
    "glass": "glass lens mirror marble jar",
    "rubber": "rubber elastic silicone eraser tyre tire latex band bands",
    "string": "string strings nylon thread yarn twine cord rope wool lace braid fishing",
    "tape": "tape",
    "fabric": "fabric cloth cotton linen felt towel knit canvas mat sock flax fleece bookcloth denim ribbon "
    "clothes jersey tights trousers microfibre",
    "clay": "clay plasticine dough playdough modelling wax putty plaster",
    "food": "food egg eggshell apple peel bread chocolate honey syrup butter cheese carrot potato chickpea bean "
    "beans seed seeds lettuce spinach pasta rigatoni fruit tomato onion sugar",
    "leaf": "leaf leaves foliage grass blades petal petals stem sprout fern moss",
    "water": "water liquid juice oil tea ice droplet",
    "ink": "ink pencil pencils graphite line lines marks mark marking markings chalk crayon stripe stripes paint highlight",
    "foam": "foam plush terry sponge polystyrene styrofoam",
    "stone": "stone limestone sandstone concrete paving tarmac granite brick rock pebble terrazzo plinth",
    "skin": "skin hand fingertips",
    "ground": "sand soil earth turf lawn gravel mud grit compost salt",
    "tabletop": "table tabletop worktop desk desktop countertop worktable surface floor bench linoleum",
}
WORD_FINISH = {word: finish for finish, words in FINISH_WORDS.items() for word in words.split()}
# These words often name a colour or a shape, so they decide only when no plain material word is present.
WEAK_WORDS = frozenset(
    re.findall(
        r"\w+",
        "clay sand stone copper brass silver chocolate honey apple tea ice ash oak walnut cedar maple leaf moss "
        "grass earth egg cork ink wax syrup porcelain enamel lacquer kraft toy cap caps lid case casing housing "
        "surface marble ruler counter band bands line lines mark marks stripe stripes label cotton wool pencil "
        "water oil juice sheet roll tray bowl cup cups tub dish funnel switch handle knob hose lead leads ball "
        "wire magnet screw hand",
    )
)


def finish_name(name: str) -> str:
    """Choose a surface finish from the English name of a material.

    Args:
        name: Material name given by the lab, such as `Turquoise paper straw`.

    Returns:
        A key of `FINISHES`; `plain` when no word names a known material.

    Examples:
        >>> finish_name("Masking tape"), finish_name("Pale clay worktop"), finish_name("Dusty violet")
        ('tape', 'tabletop', 'plain')
    """
    # In "Clear tape on paper" the tape comes first and decides.
    head = re.split(r"\b(?:on|for|under|behind|with|in)\b", name.lower())[0]
    # Only citrus skin is pitted. An apple or a potato peel stays smooth.
    if re.search(r"\b(?:lemon|lime|orange|mandarin) (?:peel|skin|rind)\b", head):
        return "peel"
    words = [word for word in re.findall(r"[a-z]+", head) if word in WORD_FINISH]
    if {"paper", "straw"} <= set(words):
        return "paper"
    if re.search(r"\b(?:paper|binder|bulldog|steel) clips?$", head.strip()):
        return "metal"
    solid = [word for word in words if word not in WEAK_WORDS] or words
    return WORD_FINISH[solid[-1]] if solid else "plain"


class _Nodes:
    """Shorten the wiring of a procedural node tree."""

    def __init__(self, tree: bpy.types.NodeTree) -> None:
        self.tree = tree

    def set(self, socket: bpy.types.NodeSocket, value) -> None:
        """Link another output or store a constant, leaving the default for None."""
        if isinstance(value, bpy.types.NodeSocket):
            self.tree.links.new(value, socket)
        elif value is not None:
            socket.default_value = value

    def add(self, kind: str, *inputs, **settings) -> bpy.types.NodeSocket:
        """Add a node, fill its first inputs with values or links and return its first output."""
        node = self.tree.nodes.new(f"ShaderNode{kind}")
        for key, value in settings.items():
            setattr(node, key, value)
        for socket, value in zip(node.inputs, inputs):
            self.set(socket, value)
        return node.outputs[0]

    def math(self, operation: str, *values) -> bpy.types.NodeSocket:
        """Combine numbers or outputs with one arithmetic step."""
        return self.add("Math", *values, operation=operation)

    def blend(self, factor, low, high) -> bpy.types.NodeSocket:
        """Mix two colours."""
        return self.add("MixRGB", factor, low, high)

    def ramp(self, value, start: float, end: float, low: float = 0, high: float = 1) -> bpy.types.NodeSocket:
        """Ease a value from one level to another between two limits."""
        return self.add("MapRange", value, start, end, low, high, interpolation_type="SMOOTHSTEP")

    def split(self, vector) -> list:
        """Separate a vector into its three axes."""
        node = self.tree.nodes.new("ShaderNodeSeparateXYZ")
        self.set(node.inputs[0], vector)
        return list(node.outputs)

    def noise(self, vector, scale: float, detail: float = 3, distortion: float = 0) -> bpy.types.NodeSocket:
        """Sample smooth noise centred on one half."""
        out = self.add("TexNoise")
        settings = {"Vector": vector, "Scale": scale, "Detail": detail, "Distortion": distortion}
        for key, value in settings.items():
            self.set(out.node.inputs[key], value)
        return out

    def stretch(self, vector, factors: tuple) -> bpy.types.NodeSocket:
        """Scale coordinates along each axis."""
        return self.add("VectorMath", vector, factors, operation="MULTIPLY")

    def bump(self, height, strength: float, distance: float, normal) -> bpy.types.NodeSocket:
        """Raise the surface by a pattern on top of an earlier normal."""
        out = self.add("Bump")
        settings = {"Height": height, "Strength": strength, "Distance": distance, "Normal": normal}
        for key, value in settings.items():
            self.set(out.node.inputs[key], value)
        return out


def _wood_grain(nodes: _Nodes, coords, grain: tuple) -> bpy.types.NodeSocket:
    """Mix fine pores with growth bands that both run along the least dense grain axis."""
    low = min(grain)
    directed = max(grain) > 2.5 * low
    along = tuple(0.12 if value == low else 1 for value in grain) if directed else (0.12, 1, 1)
    # dress_scene turns undirected fibres along the longest side of the part once its shape is known.
    turned = nodes.add("Mapping", coords)
    turned.node.name = "Fibre direction" if directed else "Free fibre direction"
    bands = nodes.noise(nodes.stretch(turned, tuple(1.3 * v for v in along)), 1, 2, 1.1)
    rings = nodes.math("SINE", nodes.math("MULTIPLY", bands, 34))
    pores = nodes.noise(nodes.stretch(turned, tuple(7 * v if v == 1 else 0.22 for v in along)), 1, 5)
    return nodes.math("MULTIPLY_ADD", rings, 0.13, nodes.math("MULTIPLY_ADD", pores, 0.8, 0.1))


def _plies(nodes: _Nodes) -> bpy.types.NodeSocket:
    """Twist the plies of a cord.

    The curve stores its length to thickness ratio, so the pitch never stretches.
    """
    along, around, _ = nodes.split(nodes.tree.nodes.new("ShaderNodeTexCoord").outputs["UV"])
    ratio = nodes.add("Attribute", attribute_type="OBJECT", attribute_name="strand").node.outputs[2]
    turns = nodes.math("MULTIPLY", nodes.math("MULTIPLY", along, ratio), 2.6)
    wave = nodes.math("ABSOLUTE", nodes.math("SINE", nodes.math("MULTIPLY_ADD", around, 6.2832, turns)))
    return nodes.math("MULTIPLY", wave, nodes.math("MINIMUM", ratio, 1))


def _veins(nodes: _Nodes, fine) -> bpy.types.NodeSocket:
    """Draw a pale midrib and side veins on blades that _shape_leaves has unrolled as a UV map."""
    along, across, _ = nodes.split(nodes.add("UVMap", uv_map="Leaf"))
    away = nodes.math("ABSOLUTE", across)
    rib = nodes.ramp(away, 0.02, 0.09, 1, 0)
    comb = nodes.math("SINE", nodes.math("MULTIPLY", nodes.math("MULTIPLY_ADD", away, -0.2, along), 50))
    veins = nodes.math("MAXIMUM", rib, nodes.ramp(comb, 0.9, 1, 0, 0.45))
    # Other foliage has no such map and reads zero here.
    drawn = nodes.math("MULTIPLY", veins, nodes.math("MINIMUM", along, 1))
    return nodes.math("MULTIPLY_ADD", drawn, 0.9, fine)


def _pattern(nodes: _Nodes, kind: str, coords, grain: tuple) -> tuple:
    """Return the fine grain with an optional coarser relief as height, strength and distance."""
    if kind == "wood":
        return _wood_grain(nodes, coords, grain), None
    fine = nodes.noise(nodes.stretch(coords, grain), 1, 4)
    if kind == "fibre":
        # Long pale and dark fibres lie mostly along the sheet in recycled board.
        fibres = nodes.noise(nodes.stretch(coords, (3.2, 14, 14)), 1, 3, 0.6)
        return nodes.math("MULTIPLY_ADD", fibres, 0.5, nodes.math("MULTIPLY", fine, 0.5)), None
    if kind == "weave":
        waves = [nodes.math("SINE", axis) for axis in nodes.split(nodes.stretch(coords, (34, 34, 34)))]
        # All three pairs of axes keep the threads crossed on folded and round cloth.
        pairs = [nodes.math("MULTIPLY", waves[i], waves[i - 1]) for i in range(3)]
        knots = nodes.math("ADD", nodes.math("ADD", pairs[0], pairs[1]), pairs[2])
        return fine, (knots, 0.6, 0.02)
    if kind == "crumple":
        return fine, (nodes.noise(coords, 0.9, 5, 0.8), 0.5, 0.16)
    if kind == "leaf":
        return _veins(nodes, fine), None
    if kind == "pits":
        cells = nodes.tree.nodes.new("ShaderNodeTexVoronoi")
        # World coordinates keep the pores one size on fruit that was stretched from a unit sphere.
        nodes.set(cells.inputs["Vector"], nodes.tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"])
        cells.inputs["Scale"].default_value = 4.2
        return fine, (nodes.ramp(cells.outputs["Distance"], 0.05, 0.45), 0.6, 0.07)
    return fine, (_plies(nodes), 0.8, 0.03) if kind == "twist" else None


def _crease_depth(relief: float) -> float:
    """Say how strongly foil creases, from none for polished parts to full at 0.6 mm of relief."""
    return min(1.0, relief / 0.06) if relief >= 0.01 else 0.0


def _creases(nodes: _Nodes, coords, normal, depth: float) -> bpy.types.NodeSocket:
    """Fold foil into flat angular facets and return their surface direction.

    Real foil reads through many small flat faces that each mirror something else. Smooth faces only mirror their
    surroundings and look like clear plastic.
    """
    warp = nodes.add("TexNoise", coords)
    warp.node.inputs["Scale"].default_value = 0.9
    bent = nodes.add("VectorMath", warp.node.outputs["Color"], (0.7, 0.7, 0.7), coords, operation="MULTIPLY_ADD")
    stretched = nodes.stretch(bent, (1, 0.6, 0.85))
    geometry = nodes.tree.nodes.new("ShaderNodeNewGeometry")
    normal = normal or geometry.outputs["Normal"]
    # Upright foil mirrors the table and reads as see-through, so its reflections lean up into the room.
    upright = nodes.math("SUBTRACT", 1, nodes.math("ABSOLUTE", nodes.split(geometry.outputs["True Normal"])[2]))
    lift = nodes.add("CombineXYZ", 0, 0, nodes.math("MULTIPLY", upright, 0.75 * depth))
    normal = nodes.add("VectorMath", normal, lift, operation="ADD")
    for scale, tilt in ((1.7, 0.26), (4.6, 0.14)):
        cells = nodes.tree.nodes.new("ShaderNodeTexVoronoi")
        nodes.set(cells.inputs["Vector"], stretched)
        cells.inputs["Scale"].default_value = scale
        amount = tilt * depth
        turn = nodes.add(
            "VectorMath", cells.outputs["Color"], (amount,) * 3, (-amount / 2,) * 3, operation="MULTIPLY_ADD"
        )
        normal = nodes.add("VectorMath", normal, turn, operation="ADD")
    return nodes.add("VectorMath", normal, operation="NORMALIZE")


def _tinted(nodes: _Nodes, color: tuple, amounts: list) -> bpy.types.NodeSocket:
    """Vary the brightness of the colour without shifting its mean."""
    level = 1.0
    for noise, share in amounts:
        # Noise mostly stays within 0.3 to 0.7, so the gain restores the stated share.
        level = nodes.math("ADD", nodes.math("MULTIPLY", nodes.math("SUBTRACT", noise, 0.5), 2.5 * share), level)
    tint = nodes.add("VectorMath", tuple(color[:3]), operation="SCALE")
    nodes.set(tint.node.inputs["Scale"], level)
    return tint


def _shade(nodes: _Nodes, look: Finish, color: tuple, grain: tuple, relief: float) -> None:
    """Wire the colour, relief and gloss of one finish into the surface shader."""
    shader = nodes.tree.nodes.get("Principled BSDF")
    coords = nodes.tree.nodes.new("ShaderNodeTexCoord").outputs["Object"]
    fine, extra = _pattern(nodes, look.pattern, coords, grain)
    # World coordinates let the slow drift run on across parts that touch.
    broad = nodes.noise(nodes.tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"], 0.22, 2)
    # A strongly directed grain is drawn on purpose, such as the page edges of a book.
    ruled = look.pattern == "" and max(grain) > 3 * min(grain)
    depth = _crease_depth(relief) if look.pattern == "crumple" else 0.0
    if depth and max(color[:3]) - min(color[:3]) < 0.15:
        # Aluminium is neutral. A bluish grey reads as tinted plastic.
        color = (0.86, 0.86, 0.86)
    mottle = max(look.mottle, 0.16) if ruled else look.mottle
    nodes.set(shader.inputs["Base Color"], _tinted(nodes, color, [(fine, mottle), (broad, look.drift)]))
    normal = nodes.add("Bevel", look.edge, samples=3) if look.edge else None
    if relief and look.relief:
        normal = nodes.bump(fine, 0.32, relief * look.relief, normal)
    if extra:
        height, strength, distance = extra
        normal = nodes.bump(height, strength, distance, normal)
    if depth:
        normal = _creases(nodes, coords, normal, depth)
    nodes.set(shader.inputs["Normal"], normal)
    settings = {
        "Metallic": look.metal,
        "Coat Weight": look.coat,
        "Coat Roughness": 0.12 if look.coat > 0.2 else 0.4,
        "Sheen Weight": look.sheen,
        "Subsurface Weight": look.depth[0],
        "Subsurface Scale": look.depth[1],
    }
    for key, value in settings.items():
        shader.inputs[key].default_value = value


def material(
    name: str,
    color: tuple,
    grain: tuple,
    relief: float,
    roughness: float | None = None,
    *,
    finish: str | None = None,
) -> bpy.types.Material:
    """Shade a part as the material that its name describes.

    Args:
        name: English name ending in the material, such as `Teal paper straw`.
        color: Linear RGB colour that the finish keeps as its mean.
        grain: Noise frequency per centimetre along each axis, consistent across separate pieces.
        relief: Height of the grain in centimetres. Zero keeps the surface smooth.
        roughness: Overrides the roughness of the finish.
        finish: Key of `FINISHES` for a name that does not describe the material.

    Returns:
        A node material whose `Principled BSDF` can still be adjusted by the lab.

    Raises:
        KeyError: If the finish does not exist.

    Examples:
        >>> cup = material("Blue mug", (0.02, 0.1, 0.4), (4, 4, 4), 0, finish="ceramic")  # doctest: +SKIP
    """
    kind = finish or finish_name(name)
    look = FINISHES[kind]
    surface = bpy.data.materials.new(name)
    if surface.node_tree is None:
        surface.use_nodes = True
    # Labs load their own copy of this module, so later passes read these facts from the scene.
    surface["finish"] = kind
    surface["recipe"] = json.dumps([list(color[:3]), list(grain), relief])
    _shade(_Nodes(surface.node_tree), look, color, grain, relief)
    shader = surface.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value = look.roughness if roughness is None else roughness
    return surface


def recolour(surface: bpy.types.Material, color: tuple) -> None:
    """Change the mean colour of a surface made by `material` and keep its grain and gloss.

    Args:
        surface: Material whose colour still comes from its finish.
        color: New linear RGB colour.

    Examples:
        >>> recolour(tabletop, (0.3, 0.44, 0.52))  # doctest: +SKIP
    """
    links = surface.node_tree.nodes["Principled BSDF"].inputs["Base Color"].links
    if links and links[0].from_node.type == "VECT_MATH":
        links[0].from_node.inputs[0].default_value = color[:3]
        surface["recipe"] = json.dumps([list(color[:3]), *json.loads(surface["recipe"])[1:]])


def box(name: str, center: tuple, size: tuple, material: bpy.types.Material, radius: float) -> bpy.types.Object:
    """Round the edges of a rectangular part with the given physical radius."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(material)
    if radius:
        bevel = obj.modifiers.new("Rounded edges", "BEVEL")
        bevel.width = radius
        bevel.segments = 5
    return obj


def light(position: tuple, target: tuple, power: float, size: float) -> None:
    """Aim a broad area light at the work surface."""
    bpy.ops.object.light_add(type="AREA", location=position)
    lamp = bpy.context.object
    lamp.data.energy = power
    lamp.data.size = size
    lamp.rotation_euler = (Vector(target) - lamp.location).to_track_quat("-Z", "Y").to_euler()


def dimensions() -> dict:
    """Read the same centimetre measurements used for the cutting sheet."""
    return json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))


def frame(scene, position, target, *, lens=None, scale=None, size=None):
    """Aim a perspective or orthographic camera without moving any of the checked parts."""
    if (lens is None) == (scale is None):
        raise ValueError("Provide either lens or scale for a camera.")
    if scene.camera is None:
        bpy.ops.object.camera_add(location=position)
        scene.camera = bpy.context.object
    camera = scene.camera
    camera.location = position
    camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()
    if scale is not None:
        camera.data.type = "ORTHO"
        camera.data.ortho_scale = scale
    else:
        camera.data.type = "PERSP"
        camera.data.lens = lens
    if size:
        scene.render.resolution_x, scene.render.resolution_y = size


def select_device(scene) -> None:
    """Use Metal when visible to Cycles on macOS, with a portable CPU fallback."""
    requested = os.environ.get("BLENDER_DEVICE", "AUTO").upper()
    if requested not in {"AUTO", "CPU", "METAL"}:
        raise ValueError("BLENDER_DEVICE must be AUTO, CPU or METAL.")
    if sys.platform == "darwin" and requested != "CPU":
        preferences = bpy.context.preferences.addons["cycles"].preferences
        if any(item[0] == "METAL" for item in preferences.get_device_types(bpy.context)):
            preferences.compute_device_type = "METAL"
            preferences.refresh_devices()
            devices = [d for d in preferences.devices if d.type == "METAL"]
            if devices:
                for device in preferences.devices:
                    device.use = device.type == "METAL"
                scene.cycles.device = "GPU"
                print("Cycles Metal:", ", ".join(d.name for d in devices), flush=True)
                return
    if requested == "METAL":
        raise RuntimeError("No Metal GPU visible to Cycles. Use BLENDER_DEVICE=AUTO for CPU fallback.")
    scene.cycles.device = "CPU"
    print("Cycles CPU", flush=True)


SUPPORT_WORDS = frozenset(
    re.findall(
        r"\w+",
        "table tabletop desk desktop worktop worktable countertop counter floor subfloor bench",
    )
)


def _spread(obj: bpy.types.Object) -> tuple[Vector, Vector]:
    """Return the lowest and highest corner of a part in world coordinates."""
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return Vector(map(min, zip(*corners))), Vector(map(max, zip(*corners)))


def _is_support(obj: bpy.types.Object) -> bool:
    """Recognise the wide table or floor below the build by its name and its size."""
    words = set(re.findall(r"[a-z]+", obj.name.lower()))
    low, high = _spread(obj)
    wide = min(high.x - low.x, high.y - low.y) >= 40
    return obj.type == "MESH" and wide and bool(words & SUPPORT_WORDS) and "tray" not in words


def _restyle_support(obj: bpy.types.Object) -> None:
    """Give a table named only by its colour the grain and gloss of a painted wooden top."""
    kept = {"wood", "fabric", "paper", "cardboard", "tabletop", "leaf"}
    if "floor" in obj.name.lower():
        kept.add("ground")
    for surface in filter(None, obj.data.materials):
        shader = surface.node_tree.nodes.get("Principled BSDF")
        if surface.get("finish") in kept | {None} or shader is None:
            continue
        roughness = shader.inputs["Roughness"].default_value
        for node in list(surface.node_tree.nodes):
            if node != shader and node.type != "OUTPUT_MATERIAL":
                surface.node_tree.nodes.remove(node)
        surface["finish"] = "tabletop"
        _shade(_Nodes(surface.node_tree), FINISHES["tabletop"], *json.loads(surface["recipe"]))
        shader.inputs["Roughness"].default_value = max(0.38, min(roughness, 0.55))


def _align_fibres(parts: list) -> None:
    """Run undirected wood grain along the longest side of the largest part that uses it."""
    longest: dict = {}
    for obj in parts:
        for surface in filter(None, obj.data.materials):
            if max(obj.dimensions) > longest.get(surface.name, (0, 0))[0]:
                # Read local axes, because the shader follows the part when it turns.
                sides = [max(axis) - min(axis) for axis in zip(*obj.bound_box)]
                longest[surface.name] = (max(obj.dimensions), sides.index(max(sides)))
    for name, (_, axis) in longest.items():
        node = bpy.data.materials[name].node_tree.nodes.get("Free fibre direction")
        if node and axis:
            node.inputs["Rotation"].default_value = (0, 0, 1.5708) if axis == 1 else (0, 1.5708, 0)


def _measure_strands(parts: list) -> None:
    """Store the length to thickness ratio that keeps the twist of each cord even."""
    for obj in parts:
        if obj.type == "CURVE" and obj.data.bevel_depth and obj.data.splines:
            length = max(spline.calc_length() for spline in obj.data.splines)
            obj["strand"] = length / (2 * obj.data.bevel_depth)


def _leaf_blade(points: list, normal: Vector) -> tuple[list, list, list]:
    """Replace one flat outline by a curved blade with the same length and width."""
    base, tip = max(((a, b) for a in points for b in points), key=lambda pair: (pair[0] - pair[1]).length)
    along = tip - base
    side = normal.cross(along).normalized()
    half = max(abs((point - base).dot(side)) for point in points)
    # A bend taken from the position keeps every render of the same leaf identical.
    bend = 0.1 + 0.12 * abs(sin(17 * base.x + 31 * base.y))
    vertices, faces, places = [], [], []
    rows, columns = 10, 6
    for row in range(rows + 1):
        t = row / rows
        width = half * sin(pi * t**0.82) ** 0.75 * (1 - 0.12 * t) if 0 < row < rows else 0.012 * half
        for column in range(columns + 1):
            s = 2 * column / columns - 1
            lift = 0.3 * half * abs(s) ** 1.4 * sin(pi * t) - bend * along.length * t * t
            lift += 0.04 * half * sin(19 * t + 5 * s) * abs(s)
            vertices.append(base + along * t + side * (s * width) + normal * lift)
            places.append((1 + t, s))
            if row and column:
                i = row * (columns + 1) + column
                faces.append((i - columns - 2, i - columns - 1, i, i - 1))
    return vertices, faces, places


def _has_flat_leaves(obj: bpy.types.Object) -> bool:
    """Recognise a mesh made only of separate leaf outlines with at least five corners."""
    if obj.type != "MESH" or {surface.get("finish") for surface in obj.data.materials if surface} != {"leaf"}:
        return False
    corners = [len(face.vertices) for face in obj.data.polygons]
    return bool(corners) and min(corners) >= 5 and sum(corners) == len(obj.data.vertices)


def _shape_leaves(obj: bpy.types.Object) -> None:
    """Turn separate leaf polygons into creased blades with veins."""
    old = obj.data
    vertices: list = []
    faces: list = []
    places: list = []
    owners: list = []
    for face in old.polygons:
        points = [old.vertices[i].co.copy() for i in face.vertices]
        blade, quads, uv = _leaf_blade(points, face.normal.copy())
        faces.extend(tuple(len(vertices) + i for i in quad) for quad in quads)
        owners.extend([face.material_index] * len(quads))
        vertices.extend(blade)
        places.extend(uv)
    mesh = bpy.data.meshes.new(old.name)
    mesh.from_pydata(vertices, [], faces)
    for surface in old.materials:
        mesh.materials.append(surface)
    mesh.polygons.foreach_set("material_index", owners)
    mesh.polygons.foreach_set("use_smooth", [True] * len(owners))
    layer = mesh.uv_layers.new(name="Leaf")
    for loop in mesh.loops:
        layer.data[loop.index].uv = places[loop.vertex_index]
    mesh.update()
    obj.data = mesh


def _fold_field(point: Vector, folds: list) -> Vector:
    """Offset a point by a sum of straight folds, continuous in space so that shared edges never tear."""
    total = Vector()
    for across, place, along, height in folds:
        total += along * height * (abs(sin((point.dot(across) - place) * 1.3)) - 0.64)
    return total / hypot(*[1] * len(folds))


def _fold_part(obj: bpy.types.Object, folds: list, middle: Vector, reach: float, step: float) -> None:
    """Cut one foil part finely and bend it, only upwards and sideways towards the middle of all the foil.

    Moving outwards or down would push a floating hull into the water around it.
    """
    mesh = bmesh.new()
    mesh.from_mesh(obj.data)
    world = obj.matrix_world.copy()
    for _ in range(9):
        long = [e for e in mesh.edges if (world @ e.verts[0].co - world @ e.verts[1].co).length > step]
        if not long:
            break
        bmesh.ops.subdivide_edges(mesh, edges=long, cuts=1, use_grid_fill=True)
    bmesh.ops.triangulate(mesh, faces=mesh.faces[:])
    inverse = world.inverted().to_3x3()
    for vertex in mesh.verts:
        point = world @ vertex.co
        push = _fold_field(point, folds) * reach
        for axis in (0, 1):
            push[axis] = abs(push[axis]) * (1 if middle[axis] > point[axis] else -1)
        push.z = abs(push.z) * 0.5
        vertex.co += inverse @ push
    for face in mesh.faces:
        face.smooth = False
    mesh.to_mesh(obj.data)
    mesh.free()


def _crumple_foil(parts: list) -> None:
    """Give creased foil bright neutral metal and folded geometry, after the lab has checked its fit."""
    # A part that also carries card or wood stays as built, so that folding never bends or polishes those.
    foils = [
        obj
        for obj in parts
        if obj.type == "MESH"
        and obj.data.materials
        and all(m and m.get("finish") == "foil" for m in obj.data.materials)
    ]
    depths = {
        m: _crease_depth(json.loads(m["recipe"])[2]) for obj in foils for m in obj.data.materials if "recipe" in m
    }
    depth = max(depths.values(), default=0.0)
    if not depth:
        return
    for surface, own in depths.items():
        shader = surface.node_tree.nodes.get("Principled BSDF")
        if own and shader:
            shader.inputs["Metallic"].default_value = 0.92
            shader.inputs["Roughness"].default_value = 0.3
    corners = [corner for obj in foils for corner in _spread(obj)]
    low, high = Vector(map(min, zip(*corners))), Vector(map(max, zip(*corners)))
    size = max(high - low)
    rng = Random(5)

    def unit() -> Vector:
        return Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()

    folds = [(unit(), rng.uniform(-4, 4), unit(), rng.uniform(0.35, 1.0)) for _ in range(26)]
    # Edge strips carry no relief of their own but must bend with the sheet that they trim.
    for obj in foils:
        _fold_part(obj, folds, (low + high) / 2, depth * min(0.11, 0.015 * size), max(0.22, size / 120))


def _shine_through(obj: bpy.types.Object) -> None:
    """Let hanging foliage glow when the light stands behind it.

    A single leaf on a table stays opaque.
    """
    if obj.type != "MESH" or len(obj.data.polygons) < 200:
        return
    for surface in filter(None, obj.data.materials):
        tree = surface.node_tree
        shader = tree.nodes.get("Principled BSDF")
        if (
            surface.get("finish") != "leaf"
            or shader is None
            or not shader.inputs["Base Color"].links
            or "lit" in surface
        ):
            continue
        surface["lit"] = True
        nodes = _Nodes(tree)
        output = next(node for node in tree.nodes if node.type == "OUTPUT_MATERIAL")
        glow = nodes.add("BsdfTranslucent", shader.inputs["Base Color"].links[0].from_socket)
        nodes.set(output.inputs["Surface"], nodes.add("MixShader", 0.3, shader.outputs[0], glow))


def _add_missing_lamps(scene, views: dict) -> None:
    """Hang a window and a fill lamp over a model that brings no light of its own."""
    if any(obj.type == "LIGHT" for obj in scene.objects):
        return
    target = Vector(views["lab"]["target"])
    reach = max(12, (Vector(views["lab"]["position"]) - target).length)
    # Light spreads with the square of the distance, so large scenes need stronger lamps.
    light(tuple(target + reach * Vector((-0.6, -0.55, 1))), tuple(target), 6 * reach**2, 0.6 * reach)
    light(tuple(target + reach * Vector((0.7, 0.4, 0.8))), tuple(target), 3 * reach**2, 0.6 * reach)


def _light_room(scene, target: Vector) -> bool:
    """Warm the strongest lamp like low sun and cool the rest.

    Leave dark rooms and coloured lamps alone.
    """
    lamps = [obj for obj in scene.objects if obj.type == "LIGHT" and obj.data.type == "AREA"]
    lamps = [lamp for lamp in lamps if min(lamp.data.color) > 0.99]
    # A torch or a bulb is the subject of its lab, so its contrast must stay as the lab set it.
    if any(obj.type == "LIGHT" and obj.data.type in {"POINT", "SPOT"} for obj in scene.objects):
        return False
    if not lamps or scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value < 0.25:
        return False
    key = max(lamps, key=lambda lamp: lamp.data.energy / (lamp.location - target).length_squared)
    _surround_room(scene, key.location - target)
    if len(lamps) == 1:
        # A lone lamp also has to fill the shadows, so it stays broad and gains a little power.
        key.data.energy *= 1.6
        key.data.color = (1, 0.96, 0.9)
        return True
    for lamp in lamps:
        lamp.data.energy *= 1.24 if lamp == key else 0.54
        lamp.data.color = (1, 0.93, 0.82) if lamp == key else (0.86, 0.94, 1)
    # A smaller window draws a readable shadow where the build touches the table.
    key.data.size = max(0.45 * key.data.size, 0.18 * (key.location - target).length)
    _let_key_lead(scene, key, target)
    return True


def _let_key_lead(scene, key: bpy.types.Object, target: Vector) -> None:
    """Move light from the walls to the key lamp where the walls would drown its shadows.

    A large build stands far from its lamps, so the even light of the room wins there and parts seem to float.
    """
    strength = scene.world.node_tree.nodes["Background"].inputs["Strength"]
    direct = key.data.energy / (pi * (key.location - target).length_squared)
    around = 0.7 * pi * strength.default_value
    if direct >= 2.5 * around:
        return
    total = 1.25 * (direct + around)
    key.data.energy *= total * 2.5 / 3.5 / direct
    strength.default_value = strength.default_value * total / 3.5 / around


def _surround_garden(scene) -> None:
    """Fill outdoor shadows with blue sky above and green ground below."""
    nodes = _Nodes(scene.world.node_tree)
    height = nodes.split(nodes.tree.nodes.new("ShaderNodeTexCoord").outputs["Generated"])[2]
    sky = nodes.blend(nodes.ramp(height, 0, 0.7), (1, 0.98, 0.94, 1), (0.8, 0.89, 1, 1))
    color = nodes.blend(nodes.ramp(height, -0.06, 0.06), (0.2, 0.27, 0.1, 1), sky)
    nodes.set(nodes.tree.nodes["Background"].inputs["Color"], color)


def _surround_room(scene, heading: Vector) -> None:
    """Fill indoor shadows from pale walls and mirror a paned window in glossy parts."""
    nodes = _Nodes(scene.world.node_tree)
    direction = nodes.tree.nodes.new("ShaderNodeTexCoord").outputs["Generated"]
    height = nodes.split(direction)[2]
    wall = nodes.blend(nodes.ramp(height, 0.2, 0.9), (0.5, 0.52, 0.54, 1), (0.68, 0.72, 0.78, 1))
    room = nodes.blend(nodes.ramp(height, -0.12, 0.08), (0.4, 0.36, 0.32, 1), wall)
    flat = hypot(heading.x, heading.y) or 1
    ahead = (heading.x / flat, heading.y / flat, 0)
    reach = nodes.add("VectorMath", direction, ahead, operation="DOT_PRODUCT").node.outputs[1]
    beside = nodes.add("VectorMath", direction, (-ahead[1], ahead[0], 0), operation="DOT_PRODUCT").node.outputs[1]
    depth = nodes.math("MAXIMUM", reach, 0.05)
    across = nodes.math("ABSOLUTE", nodes.math("DIVIDE", beside, depth))
    up = nodes.math("DIVIDE", height, depth)
    pane = nodes.math("MULTIPLY", nodes.ramp(across, 0.68, 0.72, 1, 0), nodes.ramp(across, 0.025, 0.045))
    rows = nodes.math("MULTIPLY", nodes.ramp(up, 0.16, 0.2), nodes.ramp(up, 1.4, 1.44, 1, 0))
    bar = nodes.ramp(nodes.math("ABSOLUTE", nodes.math("SUBTRACT", up, 0.75)), 0.025, 0.045)
    glass = nodes.math("MULTIPLY", nodes.math("MULTIPLY", pane, rows), bar)
    nodes.set(nodes.tree.nodes["Background"].inputs["Color"], nodes.blend(glass, room, (4.6, 4.9, 5.2, 1)))


def _wall_tone(color: tuple) -> tuple:
    """Lean a middle grey towards the colour of the table, so white lamps and dark frames stay readable."""
    grey = max(0.05, 0.3 * color[0] + 0.55 * color[1] + 0.15 * color[2])
    return tuple(0.38 * tone + 0.08 * part / grey for tone, part in zip((1.02, 1.0, 0.97), color))


def _hang_backdrop(scene, wall: tuple) -> None:
    """Show a plain, out of focus wall or sky where the camera looks past the table."""
    nodes = _Nodes(scene.world.node_tree)
    window = nodes.tree.nodes.new("ShaderNodeTexCoord").outputs["Window"]
    across, up, _ = nodes.split(window)
    far = nodes.add("VectorMath", window, (0.18, 1.05, 0), operation="DISTANCE").node.outputs[1]
    shade = nodes.math("MULTIPLY_ADD", nodes.ramp(far, 0, 0.9, 1, 0), 0.25, 0.88)
    # The dim band low on the wall reads as the far side of the room.
    shade = nodes.math("MULTIPLY", shade, nodes.ramp(up, 0.72, 0.98, 0.86, 1))
    shade = nodes.math("MULTIPLY", shade, nodes.ramp(across, 0.74, 0.86, 1, 0.92))
    view = nodes.add("VectorMath", wall, operation="SCALE")
    nodes.set(view.node.inputs["Scale"], shade)
    seen = nodes.tree.nodes.new("ShaderNodeLightPath").outputs["Is Camera Ray"]
    room = nodes.tree.nodes["Background"].outputs[0]
    output = next(node for node in nodes.tree.nodes if node.type == "OUTPUT_WORLD")
    nodes.set(output.inputs["Surface"], nodes.add("MixShader", seen, room, nodes.add("Background", view, 1.0)))


def _edge_heights(scene, axis: int, place: float, height: float) -> list[float]:
    """Return the picture heights of a straight table edge across the current view, where one is the upper border."""
    heights = []
    for offset in range(-60, 61):
        point = [0, 0, height]
        point[axis], point[1 - axis] = place, scene.camera.location[1 - axis] + offset * 4
        seen = world_to_camera_view(scene, scene.camera, Vector(point))
        if -0.02 <= seen.x <= 1.02 and seen.z > 0:
            heights.append(seen.y)
    return heights


def _rear_edge(scene, table: bpy.types.Object, parts: list) -> tuple | None:
    """Find how far the table must reach so that its rear edge clears the build in the current view."""
    camera = scene.camera
    bpy.context.view_layer.update()
    heading = camera.matrix_world.to_quaternion() @ Vector((0, 0, -1))
    axis = 0 if abs(heading.x) > abs(heading.y) else 1
    sign = 1 if heading[axis] > 0 else -1
    corners = [part.matrix_world @ Vector(corner) for part in parts for corner in part.bound_box]
    top = max(world_to_camera_view(scene, camera, corner).y for corner in corners)
    rear = max(sign * corner[axis] for corner in corners)
    low, high = _spread(table)
    limit = sign * (high if sign > 0 else low)[axis]
    for step in range(200):
        place = rear + 3 + step * 1.5
        if place >= limit:
            return None
        heights = _edge_heights(scene, axis, sign * place, high.z)
        if heights and min(heights) >= max(top + 0.05, 0.76):
            return axis, sign, place
    return None


def _trim_table(scene, supports: list, parts: list, views: dict) -> None:
    """End a table that fills the whole picture behind the build and open the view into the room."""
    if len(supports) != 1 or len(supports[0].data.vertices) != 8 or not parts:
        return
    table = supports[0]
    if "floor" in table.name.lower() or any(abs(angle) > 1e-4 for angle in table.rotation_euler):
        return
    edges = []
    for name in ("preview", "lab"):
        frame(scene, **views[name])
        edge = _rear_edge(scene, table, parts)
        if edge is None:
            return
        edges.append(edge)
    if len({edge[:2] for edge in edges}) > 1:
        return
    axis, sign, _ = edges[0]
    place = sign * max(edge[2] for edge in edges)
    low, high = _spread(table)
    for name in ("preview", "lab"):
        frame(scene, **views[name])
        bpy.context.view_layer.update()
        heights = _edge_heights(scene, axis, place, high.z)
        # A thin or slanted sliver of wall looks like a mistake, so such a table keeps filling the picture.
        if not heights or sum(max(0, 1 - height) for height in heights) / len(heights) < 0.04:
            return
    inverse = table.matrix_world.inverted()
    for vertex in table.data.vertices:
        spot = table.matrix_world @ vertex.co
        if sign * (spot[axis] - (low[axis] + high[axis]) / 2) > 0:
            spot[axis] = place
            vertex.co = inverse @ spot
    table.data.update()


def dress_scene(scene, views: dict) -> None:
    """Add daylight, a room and material detail after the lab has checked its geometry.

    Args:
        scene: Scene with the assembled build. Its measured parts keep their place and size.
        views: Camera settings of the lab for `preview` and `lab`.
    """
    bpy.context.view_layer.update()
    parts = [obj for obj in scene.objects if obj.type in {"MESH", "CURVE"} and not obj.hide_render]
    supports = [obj for obj in parts if _is_support(obj)]
    for obj in supports:
        obj["support"] = True
        _restyle_support(obj)
    _crumple_foil(parts)
    _align_fibres(parts)
    _measure_strands(parts)
    for obj in filter(_has_flat_leaves, parts):
        _shape_leaves(obj)
    for obj in parts:
        _shine_through(obj)
    _add_missing_lamps(scene, views)
    if any(obj.type == "LIGHT" and obj.data.type == "SUN" for obj in scene.objects):
        _surround_garden(scene)
        _hang_backdrop(scene, (0.4, 0.47, 0.54))
    elif _light_room(scene, Vector(views["lab"]["target"])):
        recipes = [surface["recipe"] for obj in supports for surface in obj.data.materials if "recipe" in surface]
        _hang_backdrop(scene, _wall_tone(json.loads(recipes[0])[0] if recipes else (0.6, 0.62, 0.62)))
        _trim_table(scene, supports, [obj for obj in parts if obj not in supports], views)


def focus(scene) -> None:
    """Blur only what lies clearly in front of or behind the build in the current view.

    Args:
        scene: Scene framed by `frame`. The aperture keeps every build part within a pixel of sharp.
    """
    camera = scene.camera
    bpy.context.view_layer.update()
    inverse = camera.matrix_world.inverted()
    builds = [
        obj for obj in scene.objects if obj.type in {"MESH", "CURVE"} and "support" not in obj and "prop" not in obj
    ]
    depths = [-(inverse @ (obj.matrix_world @ Vector(corner))).z for obj in builds for corner in obj.bound_box]
    depths = [depth for depth in depths if depth > 0.5]
    camera.data.dof.use_dof = bool(depths)
    if not depths:
        return
    near, far = min(depths), max(depths)
    width = scene.render.resolution_x
    if camera.data.type == "ORTHO":
        centre = (near + far) / 2
        blur = width / camera.data.ortho_scale * (far - centre) / centre
        lens = 1.0
    else:
        centre = 2 * near * far / (near + far)
        blur = camera.data.lens / camera.data.sensor_width * width * (1 / near - 1 / centre)
        lens = camera.data.lens / 1000
    radius = min(0.45 / max(blur, 1e-6), 0.012 * centre)
    camera.data.dof.focus_distance = centre
    camera.data.dof.aperture_fstop = lens / (2 * radius)


def _set_quality(scene) -> None:
    """Choose the renderer, its sampling and the tone curve shared by every lab."""
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    # Clean pixels stop early, so the larger limit is spent on soft shadows, glass and blurred edges.
    scene.cycles.samples = 48
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.03
    scene.cycles.use_denoising = True
    # Limit rare bright paths from windows and metal that would survive denoising as specks.
    scene.cycles.sample_clamp_indirect = 6
    if bpy.app.version >= (4, 0, 0):
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    else:
        scene.view_settings.view_transform = "Filmic"


def main() -> None:
    """Initialize an empty scene and save only after the lab has checked its geometry."""
    # Blender does not put the script directory on sys.path when started with -P.
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if "--composition" in sys.argv:
        scene = bpy.context.scene
        compose = runpy.run_path(sys.argv[sys.argv.index("--composition") + 1])["compose"]
        compose(scene)
        focus(scene)
        select_device(scene)
        scene.render.resolution_x = 1620
        scene.render.resolution_y = 720
        scene.render.filepath = str(Path("opening.png").resolve())
        bpy.ops.render.render(write_still=True)
        return

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.01
    scene.unit_settings.length_unit = "CENTIMETERS"
    scene.world = bpy.data.worlds.new("Daylight")
    if scene.world.node_tree is None:
        scene.world.use_nodes = True
    background = scene.world.node_tree.nodes.get("Background")
    background.inputs["Color"].default_value = (0.86, 0.92, 1, 1)
    background.inputs["Strength"].default_value = 0.43
    _set_quality(scene)
    scene.render.resolution_x = 1440
    scene.render.resolution_y = 880
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"

    views = json.loads(Path("out/views.json").read_text(encoding="utf-8"))
    model = runpy.run_path(sys.argv[sys.argv.index("--model") + 1])
    model["assemble"]()
    # Both modules import this one, so they load only now.
    staging = runpy.run_path(str(Path(__file__).with_name("staging.py")))
    staging["part_ground"](scene, views)
    dress_scene(scene, views)
    views = staging["tighten"](scene, views)
    supplies = Path("out/supplies.json")
    if supplies.is_file():
        runpy.run_path(str(Path(__file__).with_name("props.py")))["lay_out"](
            scene, views, json.loads(supplies.read_text(encoding="utf-8")), Path.cwd().name
        )
    frame(scene, **views["preview"])
    focus(scene)
    scene.render.filepath = "//preview.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(Path("out/model.blend").resolve()), relative_remap=False)
    if "--render" in sys.argv:
        # Select the local accelerator only after saving a portable scene.
        select_device(scene)
        if "--preview" in sys.argv:
            # Keep at least 300 ppi when fitted to the largest cover slot (191 × 101 pt).
            width, height = scene.render.resolution_x, scene.render.resolution_y
            scale = min(1.0, max(0.5, min(796 / width, 421 / height)))
            scene.render.resolution_x = round(width * scale)
            scene.render.resolution_y = round(height * scale)
            bpy.ops.render.render(write_still=True)
            scene.render.resolution_x, scene.render.resolution_y = width, height
        # Reframe the same checked meshes for the lab without moving any parts.
        frame(scene, **views["lab"])
        focus(scene)
        scene.render.filepath = "//lab.png"
        bpy.ops.render.render(write_still=True)
    if "--views" in sys.argv:
        model["assembly_views"]()


if __name__ == "__main__":
    main()
