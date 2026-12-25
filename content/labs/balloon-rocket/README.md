# 🚀 Balloon rocket

Ages 7–12, about 40 minutes. The child ties the line, makes the start, measures and tapes the balloon, launches and reads the distance. An adult only blows up the balloon and closes it. Does a balloon blown up to 25 cm travel further along a taut string than the same balloon at 15 cm? The child sees air leave the neck in one direction and the balloon move in the other, then compares the distance for two amounts of air. The [air cushion](../air-cushion/README.md) also uses a balloon, but there the air lifts a disc to reduce rubbing. Here the escaping air itself pushes the balloon along.

## 🧪 Family trial

Use a clear room or hallway indoors with at least 4 m of free floor. Provide one round balloon that inflates to at least 30 cm, 4 m of cotton string, one straight 20 cm drinking straw, paper sticky tape for two 10 cm strips and one 6 cm strip, two chairs with backs, a 3 m tape measure, a 30 cm ruler, a clothes peg and a pencil.

1. Tie one end of the string to the top rail of a chair back. Thread the whole straw onto the string before tying the other end to the second chair at the same height. Pull the second chair away until the string is straight. About 25 cm of string goes into each knot, leaving 3.5 m between the chair backs.
2. Fold the 6 cm tape strip over the string 30 cm from the first chair as a start flag. Lay the tape measure on the floor under the string with its free zero end under the flag. Pull its case towards the second chair and lock it.
3. An adult blows up the balloon while the child holds the ruler level beside it, until it measures 15 cm across at its widest. The adult twists the neck twice and closes it with the peg, without a knot.
4. The child slides the straw to the flag, lays the two 10 cm strips over it and lifts the balloon under the straw with its neck towards the flag. Press the hanging tape ends onto both sides of the balloon. Predict, pinch the neck between balloon and peg, take off the peg and let go without pushing. Wait until the rocket stops, look straight down and read the tape measure under the rear end of the straw.
5. Slide the straw back to the flag. The adult blows the taped balloon up to 25 cm, then to 15 cm again. Keep the string, straw, tape and release the same. If the balloon reaches the far chair, record the reading there and note "to the end".

The repeat at 15 cm shows how much two runs of the same setting differ. Repeat each size before drawing conclusions. A sagging string, a bent straw, a neck that points down or tape catching the string changes the result. The guide shows the sagging string and the drooping neck with their remedies. If a strip lifts from the balloon, press on a fresh one.

A younger helper can count down and point to where the rocket stops, without handling the balloon.

**Why it moves.** The stretched rubber squeezes the air out of the neck backwards, and the air pushes the balloon forwards. NASA describes the same pair of forces for a [jet engine](https://www.nasa.gov/aeronautics/aeronautics-stem/beginners-guide-to-aeronautics/newtons-laws-of-motion/), where exhaust flows out of the back and the thrust acts in the opposite direction. A bigger balloon holds more air, so it pushes for longer. It also meets more air resistance, so the distance is for the child to measure. The card states the cause, not the result.

**Safety.** Following the [CPSC balloon warning](https://www.cpsc.gov/s3fs-public/5087.pdf), children under eight can choke on uninflated or broken balloons, so only the adult inflates the balloon and clears away empty balloons and any burst pieces at once. The child is told never to put the balloon in the mouth, to walk around the string and to stand beside the rocket. Use a latex-free balloon if anyone has a latex allergy. Run the string away from walkways at chair-back height and take it down after play. Keep string away from babies and toddlers following the [CPSC string warning](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children).

**Estimated budget.** Allow about CZK 30 for a pack of balloons, a straw, string and tape. Borrow the chairs, tape measure, ruler and peg. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/balloon_rocket.py) reads [centimetres](dimensions.yaml). Running `make model balloon-rocket` measured a 350 cm span between the chair rails, with 25 cm of the 400 cm string in each knot. The 0.6 cm straw bore surrounds the 0.16 cm string. The 7.2 cm peg closes the twisted neck, modelled 0.8 cm thick, with one jaw above and one below. The rear end of the 20 cm straw rests against the 2 cm flag 30 cm from the first rail.

| Balloon width (cm) | Length (cm) | Lowest point above floor (cm) | Peg to chair (cm) | Tape on balloon per side (cm) | Free run (cm) |
| ------------------ | ----------- | ----------------------------- | ----------------- | ----------------------------- | ------------- |
| 15                 | 17.25       | 68.4                          | 22.0              | 3.57                          | 298.4         |
| 25                 | 28.75       | 58.4                          | 16.2              | 3.77                          | 292.6         |

The balloon is modelled as an ellipsoid 1.15 times as long as it is wide. Free run is the distance from the front of the balloon at the start to the far chair rail, so the straw can move about 293 cm with the larger balloon before it meets the chair. The 3 m tape measure covers that whole run.

The checks establish static fit. Thrust, friction on the string, string sag, the stretch of the rubber, the distances reached and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- The air pushed out of the balloon makes the balloon move forward.[^1]
- A rocket works the same way: it pushes on the gas and the gas pushes back on the rocket.[^2]
- A swimmer who pushes back on a pool wall is pushed forwards by the wall, the same pair of forces.[^7]
- How far a balloon travels along a straight line is related to the amount of air inside it when it is released.[^3] The source does not say that more air always means a longer trip, so the card says only that a bigger balloon has more air to blow out and leaves the distances to the child.
- Pieces of a broken balloon are a choking hazard for young children, so an adult collects them at once and only the adult inflates the balloon.[^4][^5]
- Strings and cords on toys can strangle a young child, so the string stays away from toddlers.[^6]

## 📝 Changelog

- **v3.1** — Clarify building step 3. Correct the English wording of steps 1 and 2. Redraw the walkthrough and building pictures 3 and 7.
- **v3.0** — Add a simpler start and a link to *Hoop glider*. Set the suggested age to 7–12 instead of 6–12. Set the time to 40 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Balloon rocket* and revise the trial heading.
- **v1.0** — Cite Vanderbilt’s comparison of balloon travel with different amounts of air.
- **v1.0** — Introduce *Balloon rocket* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Rocket Principles, Massachusetts Institute of Technology. <https://web.mit.edu/16.00/www/aec/rocket.html>. "air escapes through it and the balloon is propelled in the opposite direction." Fetched 2026-12-20.

[^2]: 5.5 Newton’s Third Law, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-5-newtons-third-law>. "the gas exerts a large reaction force forward on the rocket." Fetched 2026-12-20.

[^7]: 5.5 Newton’s Third Law, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-5-newtons-third-law>. "She pushes against the wall of the pool with her feet and accelerates in the direction opposite that of her push." Fetched 2026-12-23.

[^3]: Bottle Rockets, slide 6, Vanderbilt Student Volunteers for Science, Vanderbilt University. <https://studentorg.vanderbilt.edu/vsvs/wp-content/uploads/sites/25/2016/01/Bottle-Rockets-Training-Manual-Fall-2008.pdf>. "Repeat the experiment with more air. The balloon should travel farther." Fetched 2026-12-20.

[^4]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "Balloons mold to the throat and lungs and can completely block breathing." Fetched 2026-12-15.

[^5]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "CPSC recommends that parents immediately collect the pieces of the broken balloon" Fetched 2026-12-15.

[^6]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "Parents should never give young children toys with cords, strings, or straps that fit around the neck." Fetched 2026-12-15.
