"""Check and render the cardboard table with opposed arms and four strings.

Purpose: Model how changing the right tether length changes the clearance at the lifted edge.
Scope: Measure nominal, rigid card and inextensible strings. The tilt comparison holds the middle
    string vertical and its lower tip fixed, as the reader does with an adult. Tape strength, bending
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
    reach, base_arm, top_arm = d["arm_reach"], d["base_arm_height"], d["top_arm_height"]
    short, long = d["outer_lengths"]
    base_tip = thickness + base_arm - width / 2
    top_tip = thickness + short - top_arm + width / 2
    top_height = thickness + short

    def tilted(x: float, z: float, angle: float) -> tuple[float, float]:
        """Rotate an upper-arm point about the lower tip of the middle string."""
        dz = z - top_tip
        return x * cos(angle) - dz * sin(angle), top_tip + x * sin(angle) + dz * cos(angle)

    # Dimensions describe the visible length between the tape edges, not the cut length.
    anchors = d["outer_anchors"]
    lower = [(-reach, top_height - top_arm), (0, top_height - top_arm + width)]
    if (
        abs(base_tip - top_tip - d["inner_length"]) > 0.001
        or not 0 < width < reach < side / 2
        or not all(abs(x) < side / 2 and abs(y) < side / 2 for x, y in anchors)
        or not anchors[0][0] == anchors[1][0] < 0 < anchors[2][0]
        or not anchors[0][1] < 0 < anchors[1][1]
    ):
        raise ValueError("Check central string length and place the outer triangle around the centre")

    for setting, length in zip(("A", "B"), (short, long)):
        x = anchors[2][0]
        angles = (radians(index / 100) for index in range(1501))
        angle = min(angles, key=lambda a: abs(dist((x, thickness), tilted(x, top_height, a)) - length))
        right = dist((x, thickness), tilted(x, top_height, angle))
        left = [dist((x, thickness), tilted(x, top_height, angle)) for x, _ in anchors[:2]]
        arm_clearance = thickness + base_arm - top_height
        # The lower arm bar must stay below the upper arm bar. The upper upright
        # must also remain to the left of the lower arm, which occupies x >= 0.
        inner_gap = min(
            thickness + base_arm - width - max(tilted(x, z, angle)[1] for x, z in product(*zip(*lower))),
            -max(
                tilted(x, z, angle)[0] for x, z in product((-reach, -reach + width), (top_height - top_arm, top_height))
            ),
            min(tilted(x, top_height, angle)[1] for x in (-side / 2, side / 2)) - (top_height + arm_clearance),
        )
        if abs(right - length) > 0.005 or max(left) > short + 0.005 or inner_gap <= d["cord_diameter"]:
            raise ValueError(f"{setting}: check the tether lengths or clearance around the arms")
        edge_height = tilted(side / 2, top_height, angle)[1] - thickness
        print(
            f"{setting}: right {right:.2f} cm, left spans {left[0]:.2f}/{left[1]:.2f} cm, "
            f"right edge {edge_height:.2f} cm, tilt {degrees(angle):.2f}°, "
            f"arm/plate clearance >= {inner_gap:.2f} cm"
        )

    kraft = material("Base kraft", (0.50, 0.29, 0.15), (16, 20, 23), 0.007)
    blue = material("Top blue", (0.09, 0.34, 0.46), (16, 20, 23), 0.006)
    yellow = material("Tape", (0.85, 0.67, 0.32), (14, 17, 15), 0.003)
    orange = material("Middle string", (0.84, 0.31, 0.08), (20, 23, 24), 0.004)
    teal = material("Outer string", (0.08, 0.55, 0.40), (20, 23, 24), 0.004)
    ground = material("Warm table", (0.51, 0.50, 0.41), (12, 12, 12), 0.007)
    for name, z, sign, arm, finish in (
        ("Base", thickness, 1, base_arm, kraft),
        ("Top", top_height, -1, top_arm, blue),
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
            box(f"{name} outer tape", (x, y, z + sign * 0.03), (0.8, 1.1, 0.06), yellow, 0.02)
        box(
            f"{name} middle tape",
            (sign * 0.35, -thickness / 2, z + sign * (arm - width / 2)),
            (0.7, 0.05, 1.1),
            yellow,
            0,
        )
    for index, (x, y) in enumerate(anchors):
        finish = orange if x > 0 else teal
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
        orange,
        sides=16,
    )
    box("Table", (0, 0, -0.5), (95, 95, 1), ground, 0)
    light((-12, -16, 25), (0, 0, 5), 6200, 11)
    light((14, 8, 24), (0, 0, 5), 4200, 14)
    print(
        f"Middle string: {base_tip - top_tip:.2f} cm. Allow {d['cord_overhang']:g} cm extra per end of each cut string."
    )
