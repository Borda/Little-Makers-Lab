# 🌀 Hand-cranked propeller

## 🧪 Family trial

Use one paper rotor and one fixed tissue fringe. Compare the fringe at rest and over ten turns each way, seen from the crank side. Match the pace and wait for the fringe to settle between trials. Record whether it first moves toward the propeller, away from it or remains still. Test indoors away from draughts and have the adult hold the drive stand from behind. Set the fringe so it hangs at axle height about 5 cm in front of the centre and place its supporting box outside the blade sweep. The optional 8 cm trial moves the fringe and its support together.

[Fantech’s axial-flow guide](https://www.fantech.com.au/Content.aspx?ContentID=L1&category=axial-flow-fans) describes reversing the airflow by reversing motor rotation. The paper rotor uses two matching pitched flaps to isolate the same principle. Whether hand rotation produces a visible deflection and whether the two directions look equally strong need a physical trial.

The [University of Chicago machine guarding guidance](https://safety.uchicago.edu/occupational-health-safety/occupational-safety/machine-guarding/) identifies caught clothing and contact as hazards of rotating machinery. For this tabletop model use only light card and a blunt hand-driven straw, keep hair and fingers away from the blades and stop if a part loosens. Keep the fringe support separate from the rotor stand.

## 📐 Geometry

The [model](scripts/crank_propeller.py) checks a 16 × 4 cm blank, mirrored 45° flaps, an 8.246 cm radial sweep and 4.164 cm clearance above the table. The modelled 0.52 cm straw turns in a 0.62 cm paper sleeve. The crank clears the rear of the stand by 2.64 cm and the side box clears the sweep by 1.35 cm. The free gap to the nearest tissue edge is 3.466 cm at a setting of 5 cm and 6.466 cm at 8 cm. Card stiffness, sleeve friction, tape hold, airflow and child use await physical checks.

## 🧰 Cost estimate

Use scrap paper and card, part of a tissue, a bendy straw and tape. Estimated materials used are under CZK 15. Reuse two stable empty boxes and borrow a pencil, scissors and a ruler. No purchases recorded.

## 🔬 Checked science

- A propeller acts like a rotating wing, and the air that passes through it is the gas being pushed.[^1][^2] The card's blades are two flat tilted flaps, not a real twisted airfoil, and "like an oar in water" is only an analogy: air is not water.
- Reversing the direction of rotation reverses the airflow.[^3] This source is a fan maker, so it is a design reference, not a science text; a hand-cranked paper rotor may show a much weaker effect.
- Rotating parts can grip clothing and pull skin and limbs into a dangerous position.[^4] The source covers machinery; the card applies the same caution to a light paper rotor and keeps hair and fingers away.

## 📝 Changelog

- **v3.0** — Add the printable *Propeller, sleeve and fringe* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Crank propeller* and revise the construction steps.
- **v1.1** — Add a paper sleeve item, reword the steps and reason, and add a walkthrough drawing.
- **v1.0** — Reuse shared 3D helpers for mesh construction.
- **v1.0** — Introduce *Hand-cranked propeller* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Propeller Analysis, NASA. <https://www.nasa.gov/aeronautics/aeronautics-stem/bga/propeller-analysis/>. "The propeller acts like a rotating wing." Fetched 2026-12-20.

[^2]: Propeller Analysis, NASA. <https://www.nasa.gov/aeronautics/aeronautics-stem/bga/propeller-analysis/>. "the velocity is greater than free stream because the propeller does work on the airflow." Fetched 2026-12-20.

[^3]: Axial Flow Fans, Fantech. <https://www.fantech.com.au/Content.aspx?ContentID=L1&category=axial-flow-fans>. "Air flow direction can be reversed on fans fitted with standard three-phase motors by simply reversing the direction of rotation." Fetched 2026-12-15.

[^4]: Machine Guarding, University of Chicago Environmental Health and Safety. <https://safety.uchicago.edu/occupational-health-safety/occupational-safety/machine-guarding/>. "Rotating motion can be dangerous because it can grip clothing, and through mere skin contact force an arm or hand into a dangerous position." Fetched 2026-12-15.
