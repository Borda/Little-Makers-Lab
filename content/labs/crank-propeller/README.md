# 🌀 Hand-cranked propeller

## 🧪 Family trial

Use one card rotor and one fixed tissue fringe. Turn the crank ten times to the right, ten times to the left, then to the right again, always seen from the crank side. Match the pace and wait for the fringe to settle between trials. Record whether the strips move towards the propeller, away from it or stay still. Test indoors away from draughts. The adult holds the drive box low at the back, below the sweep of the crank. The pencil lies flat on a second box of the same height, so the fringe hangs beside the axle and 5 cm in front of the hub. Move the second box to test other distances.

With both flaps bent towards the fringe, turning the crank to the right as seen from the crank side should drive air towards the fringe, and turning it to the left should draw air away from it. This follows from the drawn geometry and needs a physical trial. The drawn side of the flaps therefore matters: a mirrored rotor swaps the two results, and one flap bent the wrong way cancels them.

[Fantech’s axial-flow guide](https://www.fantech.com.au/Content.aspx?ContentID=L1&category=axial-flow-fans) describes reversing the airflow by reversing motor rotation. The paper rotor uses two matching pitched flaps to isolate the same principle. Whether hand rotation produces a visible deflection and whether the two directions look equally strong need a physical trial.

The [University of Chicago machine guarding guidance](https://safety.uchicago.edu/occupational-health-safety/occupational-safety/machine-guarding/) identifies caught clothing and contact as hazards of rotating machinery. For this tabletop model use only light card and a blunt hand-driven straw, keep hair and fingers away from the blades and stop if a part loosens. Keep the fringe support separate from the rotor stand.

## 📐 Geometry

The [model](scripts/crank_propeller.py) checks a 16 × 6 cm blank with mirrored 45° flaps, an 8.544 cm radial sweep and 3.916 cm clearance above the table on boxes 12 cm high and 7 cm deep. The sleeve is rolled round the 0.70 cm pencil, so its modelled bore of 0.72 cm leaves the 0.60 cm straw free to turn. The rotor stays 2.982 cm from its box and the crank clears the back of the box by 2.20 cm. The fringe box clears the sweep by 1.26 cm. The free gap from the flaps to the nearest strip is 3.149 cm at a setting of 5 cm. The build needs 13.5 cm of straight straw before the bend, so the card asks for 14 cm. Card stiffness, sleeve friction, tape hold, airflow and child use await physical checks.

## 🧰 Cost estimate

Use scrap paper and card, part of a tissue, a bendy straw and tape. Estimated materials used are under CZK 15. Reuse two stable boxes of the same height, such as tea or juice boxes no more than 7 cm deep and borrow a pencil, scissors and a ruler. No purchases recorded.

## 🔬 Checked science

- A propeller acts like a rotating wing, and the air that passes through it is the gas being pushed.[^1][^2] The card's blades are two flat tilted flaps, not a real twisted airfoil, and the card only says that they push the air.
- Reversing the direction of rotation reverses the airflow.[^3] This source is a fan maker, so it is a design reference, not a science text; a hand-cranked paper rotor may show a much weaker effect.
- Rotating parts can grip clothing and pull skin and limbs into a dangerous position.[^4] The source covers machinery; the card applies the same caution to a light paper rotor and keeps hair and fingers away.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Fans with varied folds*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Propeller, sleeve and fringe* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Crank propeller* and revise the construction steps.
- **v1.1** — Add a paper sleeve item, reword the steps and reason, and add a walkthrough drawing.
- **v1.0** — Reuse shared 3D helpers for mesh construction.
- **v1.0** — Introduce *Hand-cranked propeller* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Propeller Analysis, NASA. <https://www.nasa.gov/aeronautics/aeronautics-stem/bga/propeller-analysis/>. "The propeller acts like a rotating wing." Fetched 2026-12-20.

[^2]: Propeller Analysis, NASA. <https://www.nasa.gov/aeronautics/aeronautics-stem/bga/propeller-analysis/>. "the velocity is greater than free stream because the propeller does work on the airflow." Fetched 2026-12-20.

[^3]: Axial Flow Fans, Fantech. <https://www.fantech.com.au/Content.aspx?ContentID=L1&category=axial-flow-fans>. "Air flow direction can be reversed on fans fitted with standard three-phase motors by simply reversing the direction of rotation." Fetched 2026-12-15.

[^4]: Machine Guarding, University of Chicago Environmental Health and Safety. <https://safety.uchicago.edu/occupational-health-safety/occupational-safety/machine-guarding/>. "Rotating motion can be dangerous because it can grip clothing, and through mere skin contact force an arm or hand into a dangerous position." Fetched 2026-12-15.
