# 🍼 Bottle cap opener

Ages 5–10 with an adult, about 25 minutes. How many fingertips pushing on the rim does it take to start a bottle cap turning when a card disc 4, 8 or 12 cm across sits on it? The child feels and counts the difference, then shows a friend that a push far from the middle turns the same cap more strongly. The [well winch](../well-winch/README.md) also turns a crank around an axle, but there the child counts turns per depth. Here the child compares the push needed with three wheel sizes on one axle.

## 🧪 Family trial

Work at a kitchen table. Provide an empty, dry 0.5 l PET bottle with its screw cap (EU bottle caps are now tethered to the neck: the adult snips the strap, or use a loose cap from an older bottle or a jar lid), stiff corrugated card of 28 × 13 cm, three 13 cm strips of tape, compasses (or a string and pencil), a ruler, scissors for the adult, a marker and a pencil.

1. The adult draws circles of 12, 8 and 4 cm on the card, cuts them out and the child marks each centre.
2. The child measures the width of the cap with the ruler, and the adult draws a circle just as wide on the centre of each disc. The adult cuts 8 slits from the centre to that line. The child bends the points up. Measuring instead of tracing also works for caps tethered to the neck, which EU drink bottles have used since 2024.
3. The adult closes the bare cap gently with two fingers, then draws one marker line across the cap and the neck. This line fixes the tightness for every trial.
4. The child stands the bottle on the table and pushes the 4 cm disc over the cap until the tips of the points reach the top of the cap, then wraps the points with tape.
5. The adult holds the bottle with one hand around the body. The child predicts, then rests one fingertip on the top face at the rim and pushes it round anticlockwise (seen from above). A push against the edge points at the middle and barely turns the disc. If the cap does not move, the child adds one fingertip at a time, all on the rim, until it turns. Record the number of fingertips. Write "more than 5" if a whole hand on the rim is not enough.
6. The child takes off the disc and the adult closes the bare cap back to the line. Repeat with the 8 cm and then the 12 cm disc. Keep the bottle, cap, line, hold and pushing direction the same.

Finger count is a coarse measure. Two discs may need the same number, and a strong child may turn every disc with one finger. In that case, the child compares how hard the single push felt and the adult can close the cap slightly further for all three discs, marking a new line. Repeat the whole set before drawing conclusions.

**Why it turns.** A push on the rim of a large disc acts far from the middle of the cap, so the same push gives a larger turning effect on the cap.[^1] The disc and cap act as a wheel and axle.[^2] The same rule appears in the [ruler seesaw](../ruler-seesaw/README.md) as balance at a distance. A car steering wheel uses the same principle.[^4]

**Safety.** The adult does all cutting with scissors. A loose bottle cap is a small part, so keep caps away from children under three. The bottle stays empty and dry, so no water precautions apply.

**Estimated budget.** About CZK 0–30: reuse a drink bottle and a cardboard box, and allow for a little tape. Borrow compasses, scissors, the marker and the pencil. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/cap_opener_disc.py) reads [centimetres](dimensions.yaml). It assumes a common 28 mm neck: the cap is 3.0 cm across and 1.6 cm tall, and the neck ring is 3.3 cm across. Measure the actual cap before cutting; a cap wider than 3.2 cm leaves less than the 0.4 cm minimum ring on the 4 cm disc.

Running `make model cap-opener-disc` measured the following with the disc pushed down until the 1.39 cm points reach the top of the cap. The 13 cm tape wraps the points with 1.56 cm to spare, and the 28 × 13 cm card holds the three discs side by side with 0.5 cm margins (26 × 13 cm).

| Disc (cm) | Card ring around the cap (cm) | Rim radius / cap radius | Gap above neck ring (cm) | Gap above shoulder at the cap edge (cm) |
| --------- | ----------------------------- | ----------------------- | ------------------------ | --------------------------------------- |
| 4         | 0.50                          | 1.33                    | 0.36                     | 1.79                                    |
| 8         | 2.50                          | 2.67                    | 0.36                     | 1.79                                    |
| 12        | 4.50                          | 4.00                    | 0.36                     | 1.79                                    |

The 0.36 cm gap keeps the disc off the fixed neck ring, so the card does not rub on the bottle while the cap turns.

The checks establish static fit. Thread friction, the closing torque at the line, the grip of the taped points, the push of each fingertip and the counts a child records need a physical trial. No family results are recorded.

## 🔬 Checked science

- A push on the rim of a big disc acts far from the middle of the cap, so it turns the cap harder.[^1]
- A wheel on an axle gives a bigger turning effect the larger its radius is compared with the axle’s.[^2] This is the ideal value without friction. The card counts fingers, so it gives only a rough comparison.
- A car steering wheel uses a larger radius at the rim to increase the turning effect of the driver's push.[^4]
- Small parts are a choking hazard for children under three.[^3] The page does not name bottle caps; that a loose cap is small enough to count is the card's precaution, not a quotation.

## 📝 Changelog

- **v2.1** — Show the cap fit, adult cuts, folded tabs and reset marks.
- **v2.0** — Add family play and discovery tasks to *Bottle cap opener* and revise the trial heading.
- Source the steering-wheel leverage analogy.
- **v1.0** — Introduce *Bottle cap opener* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "Also, the magnitude of the torque is greater when the lever arm is longer." Fetched 2026-12-15.

[^2]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "the ideal mechanical advantage is calculated by dividing the radius of the wheel by the radius of the axle" Fetched 2026-12-15.

[^4]: Levers That Lift, TeachEngineering, University of Colorado Boulder. <https://www.teachengineering.org/lessons/cub_simp_machines_lesson03>. "to benefit from a magnified torque, such as the case with a steering wheel." Fetched 2026-12-16.

[^3]: Small Parts for Toys and Children’s Products, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-For-Toys-And-Childrens-Products>. "that present a choking, aspiration, or ingestion hazard because of small parts are banned hazardous substances" Fetched 2026-12-15.
