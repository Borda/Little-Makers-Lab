# 🚗 Hydraulic gate

A needle-free water circuit works a tabletop barrier. The child finds the smallest measured input that lets a toy car pass, using one lane and car. [Hydraulic lift](../hydraulic-lift/README.md) measures linear output, while [Cable round a corner](../corner-cable/README.md) redirects tension and measures the barrier's free tip. This guide measures clearance at the lane and tests actual passage.

## 🧪 Family trial

Set the box and stand on a level tray indoors. Tape a cardboard pivot 3 cm high just to the right of the box and attach the barrier 5 cm from its left end. Tape output B upside down with its pad above the short end, 4 cm from the hinge. Keep its barrel and plunger clear of the car lane. Fit the lower stop under the B contact point so the arm reaches it before the end of B’s stroke, leaving about 1.85 cm vertical clearance beneath the short arm at that point. Set the right supporting block beyond the lane. The adult purges all air, leaves 6.8 ml in A, connects the seated wet output and pushes A to 6 ml. Adjust the placement of B until its plunger touches the unraised short end.

Mark a 3 cm lane centred 6 cm from the hinge. Use a single car up to 3 cm wide and about 4–4.5 cm high to make the crossing threshold observable. Hold A at 5, 4 and 3 ml, resetting at 6 ml between runs. Measure the underside of the raised barrier at the nearer edge of the lane and try to pass without touching. Release slowly and steady the barrier. If the tube slips, anything sticks, or the mechanism reaches the stop before the third mark, stop pushing. Use clean needle-free oral syringes, keep faces clear of the tube and wipe up spills.

The family previously approved borrowing the dedicated syringes and tubing for Hydraulic lift. Estimate CZK 5–30 for reused cardboard, tape and water if a matching longer tube is available. The gate must be physically trialled to establish that the pivot, stop and fluid circuit hold their settings while the car passes.

## 📐 Geometry

The [geometry model](scripts/hydraulic_gate.py) reads [centimetres](dimensions.yaml). Under ideal liquid travel, the nominal near-edge clearances are approximately 3.64, 4.27 and 4.91 cm. A car 4.5 cm high fits on the third ideal stroke. Actual movement can differ due to syringe friction, compressed air, tubing expansion and flex in the cardboard. The barrier swing and its safe stop need a physical check before publication.

## 🔬 Checked science

- In a liquid-filled hydraulic system a push at one piston changes the pressure at the other piston. An output piston can press on a lever to lift a barrier.[^1]
- Car brakes use fluid to transmit pressure from an input piston to wheel cylinders.[^2]

## 📝 Changelog

- **v3.0** — Add the printable *Barrier and lane* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic gate* and revise the construction steps.
- **v1.0** — Introduce *Hydraulic gate* with a taped pivot, syringe setup and a marked lane for clearance readings.

[^1]: Pascal’s Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "A change in pressure applied to an enclosed fluid is transmitted undiminished to all portions of the fluid and to the walls of its container." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Pressure created in the pedal cylinder is transmitted to the four wheel cylinders." Fetched 2026-12-20.
