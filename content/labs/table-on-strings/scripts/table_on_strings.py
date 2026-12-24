"""Check and render the cardboard table with opposed arms and four strings.

Purpose: Model how changing the right tether length changes the clearance at the lifted edge.
Scope: Measure nominal, rigid card and inextensible strings. The tilt comparison holds the middle
    string vertical and its lower tip fixed, as the reader does by hand. Tape strength, bending
    and reliability of the freestanding build require a physical trial.
Usage: Run make model table-on-strings from the repository root.
Outputs: Print cord distances, relative tilt and the closest clearances in both settings, and
    assemble the level, unloaded display setting on a tabletop for the opening illustration.
Failure: Raise ValueError if any fixed cord is too short or if the arms contact one another.
Used by: tools/studio.py during model checks and illustrated lab builds.
"""

from itertools import product
from math import cos, degrees, dist, radians, sin
from statistics import mean

from geometry import smooth_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the prescribed settings and render the level display configuration."""
    d = dimensions()
    side, thickness, width = d["plate_side"], d["card_thickness"], d["arm_width"]
    reach, arm_height, slit = d["arm_reach"], d["arm_height"], d["slit_length"]
    short, long = d["outer_lengths"]
    base_tip = thickness + arm_height - width / 2
    top_tip = thickness + short - arm_height + width / 2
    top_height = thickness + short

    def tilted(x: float, z: float, angle: float) -> tuple[float, float]:
        """Rotate an upper-arm point about the lower tip of the middle string."""
        dz = z - top_tip
        return x * cos(angle) - dz * sin(angle), top_tip + x * sin(angle) + dz * cos(angle)

    # Dimensions describe the visible length between the tape edges, not the cut length.
    anchors = d["outer_anchors"]
    lower = [(-reach, top_height - arm_height), (0, top_height - arm_height + width)]
    if (
        abs(base_tip - top_tip - d["inner_length"]) > 0.001
        or not 0 < width < reach < side / 2
        or not all(abs(x) < side / 2 and abs(y) < side / 2 for x, y in anchors)
        or not anchors[0][0] == anchors[1][0] < 0 < anchors[2][0]
        or not anchors[0][1] < 0 < anchors[1][1]
        or any(abs(abs(x) + slit - side / 2) > 0.001 for x, _ in anchors)
    ):
        raise ValueError("Check central string length and end each slit at a string around the centre")

    # The two loose stands must fill the gap and clear the arms and the outer strings while the child works.
    for x, y in d["stand_centres"]:
        corner = d["stand_side"] / 3**0.5
        near = min(dist((x, y), anchor) for anchor in anchors)
        if d["stand_height"] != short or abs(y) - corner <= thickness or near - corner <= d["cord_diameter"]:
            raise ValueError(
                "Move the stands clear of the arms and strings, or match their height to the short setting"
            )
        print(f"Stand at {x:g}, {y:g}: {abs(y) - corner:.2f} cm to the arms, {near - corner:.2f} cm to a string")

    for setting, length in zip(("A", "B"), (short, long)):
        x = anchors[2][0]
        angles = (radians(index / 100) for index in range(1501))
        angle = min(angles, key=lambda a: abs(dist((x, thickness), tilted(x, top_height, a)) - length))
        right = dist((x, thickness), tilted(x, top_height, angle))
        left = [dist((x, thickness), tilted(x, top_height, angle)) for x, _ in anchors[:2]]
        arm_clearance = thickness + arm_height - top_height
        # The lower arm bar must stay below the upper arm bar. The upper upright
        # must also remain to the left of the lower arm, which occupies x >= 0.
        inner_gap = min(
            thickness + arm_height - width - max(tilted(x, z, angle)[1] for x, z in product(*zip(*lower))),
            -max(
                tilted(x, z, angle)[0]
                for x, z in product((-reach, -reach + width), (top_height - arm_height, top_height))
            ),
            min(tilted(x, top_height, angle)[1] for x in (-side / 2, side / 2)) - (top_height + arm_clearance),
        )
        if abs(right - length) > 0.005 or max(left) > short + 0.005 or inner_gap <= d["cord_diameter"]:
            raise ValueError(f"{setting}: check the tether lengths or clearance around the arms")
        edge_height = tilted(x, top_height, angle)[1] - thickness
        print(
            f"{setting}: right {right:.2f} cm, left spans {left[0]:.2f}/{left[1]:.2f} cm, "
            f"height beside the right string {edge_height:.2f} cm, tilt {degrees(angle):.2f}°, "
            f"arm/plate clearance >= {inner_gap:.2f} cm"
        )

    kraft = material("Base cardboard", (0.50, 0.29, 0.15), (16, 20, 23), 0.007)
    violet = material("Coloured cardboard", (0.36, 0.22, 0.56), (16, 20, 23), 0.006)
    yellow = material("Tape", (0.85, 0.67, 0.32), (14, 17, 15), 0.003)
    navy = material("Navy string", (0.05, 0.12, 0.26), (20, 23, 24), 0.004)
    red = material("Red string", (0.70, 0.07, 0.04), (20, 23, 24), 0.004)
    dark = material("Slit shadow", (0.05, 0.03, 0.02), (10, 10, 10), 0.002)
    ground = material("Warm table", (0.51, 0.50, 0.41), (12, 12, 12), 0.007)
    for name, z, sign, arm, finish in (
        ("Base", thickness, 1, arm_height, kraft),
        ("Top", top_height, -1, arm_height, violet),
    ):
        box(name, (0, 0, z - sign * thickness / 2), (side, side, thickness), finish, 0.035)
        bar_x = sign * reach / 2
        upright_x = sign * (reach - width / 2)
        box(f"{name} upright", (upright_x, 0, z + sign * (arm - width) / 2), (width, thickness, arm - width), finish, 0)
        box(f"{name} bar", (bar_x, 0, z + sign * (arm - width / 2)), (reach, thickness, width), finish, 0)
        for offset in (-0.4, 0.4):
            box(f"{name} tape foot", (upright_x, offset, z + sign * 0.02), (width + 0.3, 0.8, 0.04), yellow, 0)
            box(
                f"{name} tape upright",
                (upright_x, thickness * offset, z + sign * 0.32),
                (width + 0.3, 0.05, 0.64),
                yellow,
                0,
            )
        for x, y in anchors:
            # A slit runs from the plate edge to the string. The tail lies taped on the outer face.
            outward = -1 if x < 0 else 1
            middle = z - sign * thickness / 2
            box(f"{name} slit", (x + outward * slit / 2, y, middle), (slit, 0.1, thickness + 0.02), dark, 0)
            face = z - sign * (thickness + 0.03)
            tail = red if x > 0 else navy
            box(f"{name} tail", (x - outward, y, face), (2, d["cord_diameter"], 0.1), tail, 0.02)
            box(f"{name} outer tape", (x - outward * 1.3, y, face - sign * 0.05), (1.2, 1.4, 0.05), yellow, 0.01)
        box(
            f"{name} middle tape",
            (sign * 0.35, -thickness / 2, z + sign * (arm - width / 2)),
            (0.7, 0.05, 1.1),
            yellow,
            0,
        )
    for index, (x, y) in enumerate(anchors):
        finish = red if x > 0 else navy
        smooth_cylinder(
            f"Outer string {index + 1}",
            (x, y, mean((thickness, top_height))),
            d["cord_diameter"] / 2,
            short,
            finish,
            sides=16,
        )
    smooth_cylinder(
        "Middle string",
        (0, -thickness / 2, mean((base_tip, top_tip))),
        d["cord_diameter"] / 2,
        d["inner_length"],
        navy,
        sides=16,
    )
    box("Table", (0, 0, -0.5), (95, 95, 1), ground, 0)
    light((-12, -16, 25), (0, 0, 5), 6200, 11)
    light((14, 8, 24), (0, 0, 5), 4200, 14)
    print(
        f"Middle string: {base_tip - top_tip:.2f} cm. Allow {d['cord_overhang']:g} cm extra per end of each cut string."
    )
