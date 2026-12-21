# 🚚 Hydraulic dump truck

Measure the bed angle at four marked control strokes with an empty bed. The [Tipper lorry](../tipping-truck/) measures the height at which a load first slides while the child lifts the bed by hand. Here cargo is an optional application after the unloaded measurements. A friend can predict which centimetre changes the angle most, then read the protractor while the operator holds still. When working alone, keep one hand on the control and read the other side of the truck from above.

## 🧰 Build and trial

Use a dry indoor table and a plastic spill tray. Use clean needle-free oral dispensers, a snug hose and cold water. Verify that the actual syringes leave at least 3 cm of easy travel, then fit the actuator in its level position. Snug-fit tubing follows the [TeachEngineering material guidance](https://www.teachengineering.org/activities/viewmaterials/wpi_hydraulic_arm_challenge). Keep the box stable, fingers out of the hinge and faces away from the tube ends. Stop as soon as the mechanism sticks, shifts or leaks. Dry all wet surfaces before continuing. For the loaded extension, put an empty catch box against the rear edge beneath the drop and use the same light, flat piece. A piece still on the bed at 3 cm is a valid observation.

The model adapts the project's stationary cardboard tipper silhouette and paired-syringe circuit. It adds a fixed side mount, transverse contact ridge and independent stroke and angle scales. Material estimate is CZK 10–30 for tape and tubing with reclaimed card and borrowed tools. No purchase or family trial was recorded.

## 📐 Geometry

The model uses a 4 cm horizontal offset from the hinge. The ridge is the contact point, while both sides of the short folded roof clear the expected underside slope. With matched 15 mm bores, inputs of 0, 1, 2 and 3 cm give modelled angles of 0.00°, 14.04°, 26.57° and 36.87°. The input transfers at most 5.30 ml of the starting 7 ml. The model checks clearance from the side wall and coverage by the bed. These are geometry calculations. Hose grip, return by gravity, stick-slip, measured angles and cargo slide remain pending physical trials.

## 🔬 Checked science

- Enclosed liquid transmits applied pressure to a second piston, as in a car's brakes.[^pressure]
- The angle calculation is the right-triangle geometry of this model. The same volume of liquid moves through equal bores in the idealised calculation, assuming negligible leakage and negligible compression. The real model may show small differences.[^model]

## 📝 Changelog

- **v3.0** — Add the printable *Bed, ridge and angle scale* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Hydraulic dump truck* and revise the trial heading.
- **v1.0** — Introduce *Hydraulic dump truck* as a Czech and English activity card with illustrations, a checked 3D model.

[^pressure]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "Hydraulic brakes use Pascal’s principle." Fetched 2026-12-20.

[^model]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "an incompressible fluid in a U-tube fitted with a movable piston on each side." Fetched 2026-12-20.
