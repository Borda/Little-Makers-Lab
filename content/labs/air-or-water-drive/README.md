# 💧 Air or water drive

The child compares how the same loaded arm responds to a stroke and the first second after release with air and water in the same syringe pair. [Air spring in a syringe](../syringe-spring/README.md) shows rebound in one sealed plunger. [Hydraulic lift](../hydraulic-lift/README.md) measures an unloaded linear water stroke.

## 🧪 Family trial

On a level tabletop, tape two matching 10 ml needle-free dosing syringes to a sturdy box with their tips down. Use a snug 24 cm tube and set both pads free of the tape and box. Use a rimmed tray. Build up a firm support for the tape hinge and let the arm rest freely on B. Attach a securely sealed 50 g rice pouch to the free arm end. Set B to 0.8 ml before levelling the hinge. Place a protractor with its centre at the hinge and use a stopwatch for the one-second reading.

At the air start, support B’s pad at the 0.8 ml mark with two stacks of card held on the barrel flange with removable tape, one on each side of the shaft. Join the tips while A is at 6 ml. The adult holds A on its mark while lowering the loaded arm onto B. Check B’s mark before recording. If the mark or arm height shifts, reseat the shims. The pad must still lift freely above them. Use the same shims in both trials.

Press A slowly to 3 ml and record the held angle. Then release and read the angle after one second to describe the return. The rice can drive B down after release with either fill. Use the held angles to compare the fillings, and score equal readings as a tie. Reset, then ask an adult to lift the arm, peel the strips off the flange, slide the shims out sideways and disconnect the tubes over the tray. Fill A and the tube with water, expelling every bubble. Leave 6.8 ml in A, wet B’s tip, depress B fully and reconnect. Push A slowly to 6 ml. Replace and retape the shims, lower the arm and compare the original start marks before scoring. Use the same arm, load, marks and timing. Keep faces away from the tube ends, stop at resistance or a leak, and wipe spills.

The family previously approved borrowing the dedicated two oral dosing syringes and tubing for the lift. The extra cardboard, tape and dry rice pouch are estimated at CZK 5–30 with a reused box. The operating point and attachment require a wet physical trial.

## 📐 Geometry

The [geometry model](scripts/air_or_water_drive.py) uses the [dimensions](dimensions.yaml), including the nominal 15 mm syringe bore from Hydraulic lift. An ideal 3 ml transfer would give about 1.7 cm at the other plunger. The 5 cm hinge offset gives about 19° at the arm. The model leaves 0.65 cm between the barrel flange and the underside of B’s pad at the start. Fit the shims to the actual gap. With the nominal bore, hose and 50 g pouch, an ideal air calculation at ambient pressure puts roughly 0.5 ml of compression before lift. Without the shims the same load can instead push B down from its marked starting point. Real shim stability, stroke, pad contact, hinge strength and the effect size at the angle scale require a physical trial.

## 🔬 Checked science

- Air under a push occupies less volume and its pressure increases. It can expand again when the opposing pressure falls.[^1]
- Hydraulic systems work through liquid that is treated as incompressible. Water in real tubing compresses far less readily than air, and the magnitude and timing here depend on load and friction.[^2]
- The air in a hollow ball compresses when the ball strikes the floor and expands again while it rebounds.[^3]

## 📝 Changelog

- **v3.0** — Add the printable *Arm and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Air or water drive* and revise the trial heading.
- **v1.0** — Introduce *Air or water drive* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Boyle's Law, University of Texas at Austin. <https://ch301.cm.utexas.edu/gases/gas-laws/boyles-law.html>. "the pressure (P) of a gas is inversely proportional to the volume (V)." Fetched 2026-12-20.

[^2]: Pascal's Principle and Hydraulics, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "It consists of an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.

[^3]: Play Ball, Bouncing the Ball, Houston Teachers Institute, University of Houston. <https://www.uh.edu/honors/resources-for-teachers/houston-teachers-institute/other-resources/pdfs/2003/the-science-in-science-fiction/barnwell.03.science-in-sci-fi.pdf#page=14>. "the more its original energy will be stored in the compressed air inside." Fetched 2026-12-20.
