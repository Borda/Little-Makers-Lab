# 🌀 Hand-cranked propeller

## 🧪 Family trial

Use one card rotor and one fixed tissue fringe. Turn the crank ten times to the right, ten times to the left, then to the right again, always seen from the crank side. Match the pace and wait for the fringe to settle between trials. Record whether the strips move towards the propeller, away from it or stay still. Test indoors away from draughts. The child steadies the weighted tower from above with one hand and cranks with the other. The pencil lies flat on a second box of the same height, so the fringe hangs beside the hub and 5 cm in front of it. Move the second box to test other distances.

With all four blades bent towards the fringe, turning the crank to the right as seen from the crank side should drive air towards the fringe, and turning it to the left should draw air away from it. The model derives this direction separately for each blade. It needs a physical trial. The printed side of the rotor therefore matters: a mirrored rotor swaps the two results, and a blade bent the wrong way works against the others. The pattern repeats by quarter turns and is never mirrored, so the one instruction “bend each dark blade towards you” gives every blade the same pitch direction.

[Fantech’s axial-flow guide](https://www.fantech.com.au/Content.aspx?ContentID=L1&category=axial-flow-fans) describes reversing the airflow by reversing motor rotation. The card rotor uses matching pitched blades to isolate the same principle. Whether hand rotation produces a visible deflection and whether the two directions look equally strong need a physical trial.

The [University of Chicago machine guarding guidance](https://safety.uchicago.edu/occupational-health-safety/occupational-safety/machine-guarding/) identifies caught clothing and contact as hazards of rotating machinery. For this tabletop model use only light card blades and an unsharpened pencil turned by hand, keep hair and fingers away from the blades and stop if a part loosens. Keep the fringe support separate from the tower.

## 🏗️ Construction

A hexagonal pencil is the axle. It turns in round holes in both walls of a closed box, so two supports 7 cm apart carry it. The adult cuts a small star through the rotor and its hub disc. The pencil bends the star into six tabs that lie on its six flat sides, and a rubber band clamps them. No glue has to dry and no part has to grip a round stick. A second band stops the rotor sliding forwards, and a third keeps it away from the tower. One clothespin clamps the pencil as the crank arm, and a second one on its leg is the handle.

Each blade is one piece with the hub: a flat rib and a pitched flap form an angle that resists bending, and the hub disc reaches 0.75 cm past the start of every fold. The outer 1 cm of the disc stays free of glue, so it backs the folds without holding the blades flat. A bag of rice holds the tower. The easier start uses the rotor on its pencil, rolled between the palms, before the tower exists.

This build replaces a two-flap strip on a bendy straw that an adult had to hold. Nobody has built the new version yet, so only the geometry is verified.

## 📐 Geometry

The [model](scripts/crank_propeller.py) turns one blade pattern by quarter turns and measures each finished blade. All four have a pitch of 45.0° and push air towards the fringe when the crank turns right. The rotor sweeps a radius of 7.089 cm, stays 7.91 cm above the table and 2.94 cm from the tower. The hub disc covers 0.75 cm of each folded blade root. The six tabs are 0.35 cm long and lie under a band 0.60 cm wide. The slits of the 1 cm star reach 0.10 cm past the corners of a 0.80 cm pencil. The pencil has 0.20 cm of play in the 1 cm holes. The third band stays 0.40 cm from the front wall and the clothespin 0.30 cm from the back wall. The handle runs 4.60 cm from the pencil, and 2.70 cm of a 15 cm pencil sticks out behind the crank. The fringe hangs 2.18 cm from the nearest blade edge at a setting of 5 cm, and its tips end 4.30 cm below the axle, inside the swept ring. The fringe box clears the sweep by 1.41 cm.

With 0.5 kg of rice in a box 10 cm wide, a sideways push of about 1.2 N on the raised handle would start to tip an unsupported tower. The light rotor itself needs little force, so the child steadies the tower from above and the build has no extra foot. Band and clothespin grip, friction in the holes, airflow and child use await physical checks.

## 🧰 Cost estimate

Use one sheet of card, part of a tissue, three rubber bands, tape and glue. Estimated materials used are under CZK 15. Reuse two matching boxes 16–20 cm high and no more than 7 cm deep, such as tea or biscuit boxes. Borrow a sealed 0.5 kg bag of rice, two wooden clothespins, two pencils, scissors, a ruler and an awl, all of which stay usable. No purchases recorded.

## 🔬 Checked science

- A propeller acts like a rotating wing, and the air that passes through it is the gas being pushed.[^1][^2] The card's blades are four flat tilted flaps, not a real twisted airfoil, and the card only says that they push the air.
- Reversing the direction of rotation reverses the airflow.[^3] This source is a fan maker, so it is a design reference, not a science text; a hand-cranked paper rotor may show a much weaker effect.
- Rotating parts can grip clothing and pull skin and limbs into a dangerous position.[^4] The source covers machinery; the card applies the same caution to a light paper rotor and keeps hair and fingers away.

## 📝 Changelog

- **v5.0** — Rebuild *Crank propeller* as a free-standing table fan: a one-piece rotor with four matching blades, a hexagonal pencil axle through both walls of a weighted tower and a clothespin crank. The child now runs the test without an adult holding the box. Add a simpler start without the tower, a new template and new drawings. Set the time to 40–75 minutes.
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
