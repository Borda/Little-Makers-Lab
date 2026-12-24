"""Model two trunks with different bark, two blank half sheets and a flat crayon.

Purpose: Check that sheet, hand and crayon fit the trunks and show the finished setup without a rubbing.
Scope: Work in centimetres with the ground at zero. One trunk carries deep wavy cracks, the other small ripples.
    The bark is simplified and does not describe a particular species.
Usage: Run make model bark-rubbing or make render bark-rubbing from the repository root.
Outputs: Populate the shared studio with both trunks, the sheets, the crayon and a lawn.
Failure: Raise ValueError if a sheet is wider than a trunk, the crayon cannot span a crack or parts collide.
Used by: The local studio workflow for the bark-rubbing lab's illustrated opening.
"""

from math import cos, hypot, pi, sin, tau
from random import Random

import bpy
from studio import box, dimensions, material


def _mesh(name: str, vertices: list, faces: list, *finishes: bpy.types.Material) -> bpy.types.Object:
    """Place a mesh with its materials in the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for finish in finishes:
        mesh.materials.append(finish)
    return obj


def _crack(d: dict, angle: float, z: float) -> float:
    """Return how deep the rough bark is cut at one place, from 0 on a ridge to 1 in a crack."""
    pitch = tau / d["furrows"]
    index = round(angle / pitch) % d["furrows"]
    away = 9.0
    for k in (index - 1, index, index + 1):
        wander = 0.24 * pitch * sin(0.31 * z + 1.7 * (k % d["furrows"])) + 0.1 * pitch * sin(0.9 * z + k)
        gap = abs((angle - k * pitch - wander + pi) % tau - pi) * d["trunk_radius"][0]
        away = min(away, gap)
    # Short bridges interrupt each crack, as on old bark.
    bridge = max(0.0, sin(0.42 * z + 2.3 * index)) ** 8
    return max(0.0, 1 - (away / (d["furrow_width"] / 2)) ** 2) * (1 - 0.85 * bridge)


def _trunk(d: dict, which: int, finishes: tuple) -> list[float]:
    """Raise one trunk with a flared foot and return the radii of the bark at mid height."""
    radius, height = d["trunk_radius"][which], d["trunk_height"]
    around, up = 1440, 180
    vertices: list[tuple] = []
    faces: list[tuple] = []
    dark: list[bool] = []
    middle: list[float] = []
    for j in range(up + 1):
        z = height * j / up
        for i in range(around):
            a = tau * i / around
            if which == 0:
                cut = _crack(d, a, z)
                r = radius - d["furrow_depth"] * cut
            else:
                cut = 0.0
                r = radius + d["smooth_ripple"] * sin(5 * a + 0.2 * z) * cos(0.35 * z)
            if j == up // 2:
                middle.append(r)
            flare = 1 + 0.16 * max(0.0, 1 - z / 9) ** 2 * (1 + 0.3 * sin(5 * a))
            vertices.append((d["trunk_x"][which] + r * flare * cos(a), r * flare * sin(a), z))
            dark.append(cut > 0.45)
    for j in range(up):
        for i in range(around):
            k = (i + 1) % around
            faces.append((j * around + i, j * around + k, (j + 1) * around + k, (j + 1) * around + i))
    trunk = _mesh(("Rough bark", "Smooth bark")[which], vertices, faces, *finishes)
    for face in trunk.data.polygons:
        face.use_smooth = True
        face.material_index = int(sum(dark[v] for v in face.vertices) >= 2) if which == 0 else 0
    return middle


def _lawn(keep_out: list[tuple]) -> None:
    """Spread short grass around the sheets and the crayon."""
    rng = Random(11)
    vertices: list[tuple] = []
    faces: list[tuple] = []
    box("Turf", (0, 40, -1), (420, 300, 2), material("Mown lawn", (0.2, 0.33, 0.075), (0.8, 0.8, 1), 0.2), 0)
    for _ in range(52000):
        x, y = rng.uniform(-70, 70), rng.uniform(-48, 80)
        if any(abs(x - cx) < w / 2 + 1.2 and abs(y - cy) < h / 2 + 1.2 for cx, cy, w, h in keep_out):
            continue
        a, n, tall = rng.random() * tau, len(vertices), rng.uniform(0.7, 2.4)
        dx, dy = cos(a), sin(a)
        vertices += [
            (x - 0.13 * dy, y + 0.13 * dx, 0),
            (x + 0.13 * dy, y - 0.13 * dx, 0),
            (x + 0.8 * dx, y + 0.8 * dy, tall),
        ]
        faces.append((n, n + 1, n + 2))
    greens = [(0.24, 0.42, 0.08), (0.36, 0.5, 0.12), (0.14, 0.33, 0.06)]
    grass = _mesh("Grass", vertices, faces, *[material("Grass", c, (3, 5, 5), 0.006) for c in greens])
    for face in grass.data.polygons:
        face.material_index = rng.randrange(3)


def _crayon(d: dict, x: float, y: float) -> None:
    """Lay a thick crayon with a short cone on the ground."""
    length, thick = d["crayon"]
    r, cone = thick / 2, 1.3
    n = 48
    profile = [(0, 0), (r * 0.94, 0), (r, 0.06), (r, length - cone), (0.32 * r, length - 0.1), (0, length)]
    vertices = [
        (x - length / 2 + s, y + q * cos(tau * i / n), r + q * sin(tau * i / n)) for q, s in profile for i in range(n)
    ]
    faces = [
        (k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i)
        for k in range(len(profile) - 1)
        for i in range(n)
    ]
    _mesh("Orange crayon", vertices, faces, material("Orange wax", (0.95, 0.3, 0.03), (3, 3, 3), 0.004))


def assemble() -> None:
    """Check the fit of sheet, hand and crayon, then build the setup."""
    d = dimensions()
    width, tall, thick = d["paper"]
    length, crayon = d["crayon"]
    pitch = tau * d["trunk_radius"][0] / d["furrows"]
    if any(2 * r <= width for r in d["trunk_radius"]):
        raise ValueError("Each trunk must be wider than the sheet")
    if tall / 2 <= d["hand"]:
        raise ValueError("The upper half of the sheet must hold a whole hand")
    if length <= pitch + d["furrow_width"]:
        raise ValueError("The flat crayon must span two ridges across a crack")

    bark = material("Brown bark", (0.27, 0.15, 0.075), (4, 4, 0.7), 0.1)
    crack = material("Dark bark", (0.07, 0.036, 0.018), (4, 4, 0.7), 0.05)
    grey = material("Grey bark", (0.42, 0.44, 0.41), (0.7, 0.7, 3), 0.015)
    depths = [max(m) - min(m) for m in (_trunk(d, 0, (bark, crack)), _trunk(d, 1, (grey,)))]
    if depths[0] < 0.6 or depths[0] < 10 * depths[1]:
        raise ValueError(f"The two barks must differ clearly, not {depths[0]:.2f} and {depths[1]:.2f} cm")

    y = -30.0
    places = [(x, y, width, tall) for x in d["trunk_x"]]
    for (cx, cy, w, h), trunk_x, radius in zip(places, d["trunk_x"], d["trunk_radius"], strict=True):
        if hypot(0, cy + h / 2) <= 1.25 * radius:
            raise ValueError("A sheet runs under the trunk")
        box(
            "White paper sheet",
            (cx, cy, thick / 2 + 0.02),
            (w, h, thick),
            material("White paper", (0.93, 0.93, 0.9), (4, 4, 4), 0.002),
            0,
        )
    if d["trunk_x"][1] - d["trunk_x"][0] - width <= length + 2:
        raise ValueError("The crayon needs room between the sheets")
    _crayon(d, 0, y)
    _lawn([*places, (0, y, length, crayon)])
    print(
        f"Crack depth {depths[0]:.2f} cm against {depths[1]:.2f} cm, ridge spacing {pitch:.1f} cm, crayon {length} cm"
    )
