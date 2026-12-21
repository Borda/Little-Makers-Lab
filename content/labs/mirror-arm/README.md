# 🪞 Mirror arm

Move one joint on the leading arm and compare the size of the corresponding angle change on the follower. Reset both arms between the lower and upper joint tests. The follower naturally moves in the opposite direction because one syringe retracts as the other extends. Read each motion against its own start mark. Use the fixed box as the level reference for the lower joint and the moving lower link as the reference for the elbow. [Hydraulic arm](../hydraulic-hand/) tests the grip of a single paired actuator. This model checks how closely two independently linked joints copy movement.

## 🧰 Build and trial

Use a dry level indoor table and a plastic spill tray. An adult makes holes, fills and connects the two pairs and checks that every attachment stays secure before the child moves the leading arm. Fit matching oral syringes and snug tubing as in the [TeachEngineering material guidance](https://www.teachengineering.org/activities/viewmaterials/wpi_hydraulic_arm_challenge). Use cold water and leave a loose, unkinked loop at each moving end. Stop if a joint sticks, a tube pulls or water leaks. Use card tabs with short bits of straw as stand-offs where adjoining parts rub. Before filling, move both arms through their start and test angles with the cylinders dry. Pin-to-pin travel must cover the measured geometry without a cylinder reaching its end or binding. At each start position, mark the plunger against its barrel. Fill each cylinder to this mark and fill each tube over the tray until water exits bubble-free. Join water-filled tips and recheck the start marks. Assist the child while fitting the second arm in its raised start position. Ignore the result of a test if the stationary reference joint drifted visibly. A friend can read one scale or predict which joint will match more closely. Material estimate with borrowed tools and reclaimed card is CZK 20–60. No material purchases were recorded.

## 📐 Geometry

The digital model uses the same 16 cm first link, 7 cm second link, 2.5 cm crank and actuator pin geometry on each arm. The two bases are parallel, 16 cm centre to centre. In the equal-bore model a 15° lower-joint move on the leader predicts a 16.61° change on the follower. A 20° upper-joint move predicts a 21.96° change. The nominal pin spacings across the four cylinders run from 7.78 cm at A’s upper start to 10.54 cm at B’s lower start. That range fits the model’s 7 cm collapsed spacing and nominal 15 mm bore. Measure each real syringe between its tab holes and dry-fit the ends of each test before connecting the hoses. An equal transferred stroke produces slightly different angle changes because the starting linkage angles differ. Tube length and slack are a design allowance. Fit, priming, arm weight, joint play, leakage and the role of bubbles in the measured error remain pending physical trials.

## 🔬 Checked science

- Enclosed liquid transmits applied pressure from one piston to another, as in a car's braking system.[^pressure]
- Equal cylinder geometry gives equal piston displacement in the idealised volume model. This geometry maps corresponding strokes to angle changes around different starts. The actual angles depend on the fit of each arm.[^model]

## 📝 Changelog

- **v3.0** — Add the printable *Twin arms and scale* sheet and expand the illustrated build to 12 steps.
- **v2.0** — Add family play and discovery tasks to *Mirror arm* and revise the construction steps.
- **v1.0** — Introduce *Mirror arm* with distinct syringe mounts and matched hydraulic circuits.

[^pressure]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Hydraulic brakes use Pascal’s principle." Fetched 2026-12-20.

[^model]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.
