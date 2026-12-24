# 🖐️ Hydraulic arm

Use water to close a paper hand around a ball and open it again. The thumb sits on plunger B and the palm with four fingers is glued to a fixed box. The child predicts with an arrow where the other plunger goes for three moves: press A, pull A, push B in. Keep the barrels, tray, box and ball the same. The [hydraulic lift](../hydraulic-lift/) uses the same syringes to measure how far a platform rises. Here the child finds which moves close the hand and which open it, and that pushing B drives A out.

## 📚 Sources and setup

- Water displaced by one plunger advances the other. The tabletop hand adapts the paired-syringe exercise by holding one barrel opposite a fixed box. [TeachEngineering fluid forces activity](https://www.teachengineering.org/activities/rice-3008-fluid-forces-bridges-hydraulic-systems-activity), [OpenStax on hydraulics](https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics)
- The child primes the syringes over a dry indoor tray, as in the hydraulic lift, and an adult checks both joints. Use only clean needle-free oral dispensers, snug tubing and cold water. Fill A, purge the tube, refill to 10 ml with the tube end under water and stop at 6 ml. Seat plunger B fully and join it under water. Wipe everything dry before taping. Keep fingers out of the gap. Stop if a joint shifts, a plunger sticks or water escapes. [TeachEngineering syringe and tubing fit](https://www.teachengineering.org/activities/viewmaterials/wpi_hydraulic_arm_challenge), [Czech State Health Institute on home injury prevention](https://szu.gov.cz/publikace-szu/zdravotne-vychovne-materialy/publikace-tematicky/prevence-urazu/)
- The family can borrow the same two 10 ml oral dispensers and suitable tubing as for the lift. The built-in supplies are reused cardboard, card, paper, tape, glue and tap water. Estimated cost is below CZK 10 using borrowed equipment. No supplies were purchased. An example compatible size to check against the actual tips was listed at CZK 19 per metre.

## 📐 Geometry

`make model hydraulic-hand` checks a 24.00 cm hose with 0.60 cm of overlap at each tip and 0.58 cm of clearance to the tray's left inside edge. The opening shows the hand at rest, so it does not give away the result.

| Position            | Gap (cm) | Travel of B (cm) | Reading on A (ml) |
| ------------------- | -------: | ---------------: | ----------------: |
| At rest or A pulled |     3.00 |             0.00 |              6.00 |
| Holding a 2 cm ball |     2.00 |             1.00 |              4.23 |
| Holding a 1 cm ball |     1.00 |             2.00 |              2.47 |

The model uses a 15 mm bore, a 9 × 6 × 3.2 cm box and 0.4 mm card. The readings change with the real bore and with a ball that squashes. The hand (60 × 115 mm) matches the box lid and the thumb (20 × 55 mm) matches the plunger end, so the sheet cannot be enlarged. The thumb tail lies above the shaft and clears the barrel. Seal grip, friction, the taped thumb and operation by a child need a bench trial.

## 🔬 Checked science

- Pressure applied to an enclosed fluid is passed on to all of it, so pressing plunger A pushes water to plunger B.[^1]
- Pulling one plunger back also moves the other one back, as in a paired-syringe bridge.[^5]
- A hydraulic system is modelled with an incompressible fluid.[^2] This is simplified: real liquids squash very slightly, and an excavator study includes a bulk-modulus term for the oil, so "cannot be squashed" is the textbook ideal.[^3]
- Excavators move their joints with pumped hydraulic oil, so the digger example holds.[^4]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Air or water drive*. Set the suggested age to 7–12 instead of 8–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Fingers and parcel* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Hydraulic arm* and revise the construction steps.
- Drop the tubing shop address and keep the listed price.
- **v1.1** — Add checked-science sources, reword the build steps and rename the return and guess labels.
- **v1.0** — Introduce *Hydraulic arm* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "it is transmitted undiminished to all portions of the fluid and to the walls of its container." Fetched 2026-12-15.

[^5]: Fluid Forces: Powering Bridges with Hydraulic Systems, TeachEngineering. <https://www.teachengineering.org/activities/rice-3008-fluid-forces-bridges-hydraulic-systems-activity>. "The platform is lowered by pulling the syringe attached to the bottom base." Fetched 2026-12-23.

[^2]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "It consists of an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-15.

[^3]: Constructing Hydraulic Robot Models Using Memory-Based Learning, Murali Krishna and John Bares, Journal of Aerospace Engineering, authors’ copy, p. 7. <https://s3-eu-west-1.amazonaws.com/pstorage-cmu-348901238291901/12033689/file.pdf#page=7>. "bulk modulus of the oil". Fetched 2026-12-20.

[^4]: Constructing Hydraulic Robot Models Using Memory-Based Learning, Murali Krishna and John Bares, Journal of Aerospace Engineering, authors’ copy, p. 4. <https://s3-eu-west-1.amazonaws.com/pstorage-cmu-348901238291901/12033689/file.pdf#page=4>. "drive the hydraulic cylinders". Fetched 2026-12-20.
