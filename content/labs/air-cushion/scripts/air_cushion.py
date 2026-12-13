"""Build the disc hovercraft and check its valve and clearance.

Purpose: Model how the pop-up neck fits the disc, and compare the resting and lifted configurations.
Scope: Work in centimetres. The open configuration uses an illustrated clearance to reveal
    the air path. The bulb is a static model and no airflow, lift or friction is simulated.
Usage: Run make model air-cushion or make render air-cushion from the project root.
Outputs: Log the measured disc diameter, inlet and outlet sizes, valve travel and tabletop clearance.
    Keep the cap open in the saved Blender view.
Failure: Raise an error before saving if a fitted neck blocks the outlet or the two valve positions do not fit.
Used by: The shared Blender studio for the hovercraft lab opening and chapter preview.
"""

from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _lathe(name, profile, finish, *, ridges=False):
    """Turn a radial profile into a round mesh with an optional ridged grip."""
    count = 96
    vertices = []
    for radius, height in profile:
        for i in range(count):
            angle = tau * i / count
            r = radius
            if ridges and radius == profile[0][0]:
                r -= 0.045 * (i % 3 == 1)
            vertices.append((r * cos(angle), r * sin(angle), height))
    faces = [
        (lower + i, lower + (i + 1) % count, lower + count + (i + 1) % count, lower + count + i)
        for lower in range(0, count * (len(profile) - 1), count)
        for i in range(count)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _ring(name, outer, inner, bottom, height, finish, *, ridges=False):
    """Make a solid ring while keeping the opening available for the air path."""
    top = bottom + height
    profile = [(outer, bottom), (outer, top), (inner, top), (inner, bottom), (outer, bottom)]
    return _lathe(name, profile, finish, ridges=ridges)


def _balloon(d, base, collar, latex):
    """Stretch the balloon neck around the cap and show the inflated envelope."""
    radius = d["balloon_diameter"] / 2
    # The closed curve tapers to a rounded crown, leaving an open collar around the nozzle.
    profile = [
        (collar, base - 0.33),
        (collar + 0.09, base - 0.32),
        (collar + 0.09, base - 0.21),
        (collar + 0.01, base - 0.15),
        (collar + 0.01, base + 0.34),
    ]
    profile.extend(
        (radius * r, base + radius * z)
        for r, z in [
            (0.18, 0.12),
            (0.31, 0.19),
            (0.51, 0.29),
            (0.70, 0.42),
            (0.85, 0.58),
            (0.94, 0.76),
            (0.99, 0.95),
            (1.0, 1.14),
            (0.97, 1.34),
            (0.89, 1.52),
            (0.77, 1.70),
            (0.60, 1.84),
            (0.39, 1.95),
            (0.18, 2.01),
            (0.002, 2.03),
        ]
    )
    obj = _lathe("Inflated balloon", profile, latex)
    obj.modifiers.new("Smooth balloon", "SUBSURF").levels = 1
    return obj


def assemble() -> None:
    """Check that the valve can move, the neck grips and the air path has clearance."""
    d = dimensions()
    disc_radius, hole = d["disc_diameter"] / 2, d["disc_hole"] / 2
    cap_radius, bore = d["cap_diameter"] / 2, d["cap_bore"] / 2
    collar, outlet = d["spout_diameter"] / 2, d["spout_bore"] / 2
    if not 0 < outlet < hole < collar < bore < cap_radius < disc_radius:
        raise ValueError("Check the open air path, overlapping cap base and disc hole.")

    foil = material("CD metallic edge", (0.62, 0.70, 0.75), (8, 8, 8), 0.007, 0.3)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.67
    label = material("Teal disc label", (0.035, 0.32, 0.35), (7, 7, 8), 0.005, 0.5)
    body = material("Blue cap grip", (0.027, 0.16, 0.33), (13, 13, 10), 0.007, 0.40)
    plastic = material("Warm white spout", (0.88, 0.82, 0.69), (10, 10, 10), 0.005, 0.34)
    latex = material("Orange balloon latex", (0.97, 0.23, 0.032), (18, 18, 18), 0.004, 0.29)
    parts = []
    thickness = d["disc_thickness"]
    disc = _ring("CD", disc_radius, hole, 0, thickness, foil)
    parts.extend(
        [
            disc,
            _ring("Printed CD face", disc_radius - 0.16, hole + 0.55, thickness, 0.012, label),
            _ring("Plastic cap base", cap_radius, bore, thickness + 0.012, d["cap_height"], body, ridges=True),
            _ring("Glue seam", cap_radius + 0.06, cap_radius - 0.04, thickness, 0.07, plastic),
        ]
    )
    base = thickness + 0.012 + d["cap_height"]
    # The narrow mouth shuts against a fixed centre stem. Opening lifts the mouth clear
    # while the broader interior still has room around the stem for the air to pass.
    stem_tip = base + 0.32
    lip = 0.12
    spout = _lathe(
        "Movable spout",
        [
            (collar, base - 0.80),
            (collar, stem_tip),
            (outlet, stem_tip),
            (outlet, stem_tip - lip),
            (0.44, stem_tip - lip),
            (0.44, base - 0.80),
            (collar, base - 0.80),
        ],
        plastic,
    )
    parts.append(_ring("Spout guide", bore, collar, base - 0.25, 0.25, body))
    stem_support = base - 0.90
    parts.append(box("Valve stem support", (0, 0, stem_support), (2 * bore + 0.08, 0.24, 0.16), body, 0.02))
    stem = _lathe(
        "Fixed valve stem",
        [
            (outlet, stem_support),
            (outlet, stem_tip),
            (0.0001, stem_tip),
            (0.0001, stem_support),
            (outlet, stem_support),
        ],
        plastic,
    )
    parts.append(stem)
    balloon = _balloon(d, base + 0.32, collar, latex)

    vertices = [v.co for v in disc.data.vertices]
    disc_width = max(v.x for v in vertices) - min(v.x for v in vertices)
    inner_radius = min(v.xy.length for v in vertices)
    balloon_width = 2 * max(v.co.xy.length for v in balloon.data.vertices)
    model_floor = min(v.z for v in vertices)
    if not (
        isclose(disc_width, d["disc_diameter"], abs_tol=0.00001)
        and isclose(inner_radius, hole, abs_tol=0.00001)
        and isclose(balloon_width, d["balloon_diameter"], abs_tol=0.00001)
    ):
        raise ValueError("Check measured CD and balloon diameters and the CD opening.")
    travel = d["valve_travel"]
    mouth = [v.co for v in spout.data.vertices if isclose(v.co.xy.length, outlet, abs_tol=0.00001)]
    seat = max(v.co.z for v in stem.data.vertices)
    mouth_floor = min(v.z for v in mouth)
    mouth_top = max(v.z for v in mouth)
    if not (isclose(mouth_top, seat, abs_tol=0.00001) and mouth_floor < seat < mouth_floor + travel and travel < 0.80):
        raise ValueError("The movable lip must seal on the stem when shut and clear it when open.")
    for lift, opened in ((0, 0), (d["illustrated_clearance"], travel)):
        for part in parts:
            part.location.z = lift
        spout.location.z = balloon.location.z = lift + opened
        state = "Open" if opened else "Closed"
        print(f"{state}: disc bottom {model_floor + lift:.2f} cm above table; slider rise {opened:.2f} cm")
    print(f"Open lip-to-stem clearance {mouth_floor + travel - seat:.2f} cm")
    # The closed valve checks contact; the open gap is an illustration, not a measured hover height.
    if d["illustrated_clearance"] <= 0 or not isclose(model_floor, 0, abs_tol=0.00001):
        raise ValueError("Show table contact when shut and an unobstructed gap when open.")
    print(
        f"CD {disc_width:.2f} cm; hole {2 * inner_radius:.2f} cm; outlet {2 * outlet:.2f} cm; balloon {balloon_width:.2f} cm"
    )

    wood = material("Pale birch table", (0.69, 0.58, 0.43), (0.7, 7, 11), 0.014)
    tape = material("Sea blue start tape", (0.08, 0.28, 0.48), (9, 9, 9), 0.006)
    box("Background table", (0, 0, -1), (125, 150, 2), wood, 0.18)
    box("Start tape", (0, 7.3, 0.008), (24, 0.75, 0.016), tape, 0.007)
    light((-20, -27, 38), (0, 0, 7), 12900, 25)
    light((17, 15, 30), (0, 0, 7), 9800, 20)
