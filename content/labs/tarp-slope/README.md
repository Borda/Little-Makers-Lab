# ⛺ A sloping tarp

## 🧪 Family trial

Compare how much water a small taut roof holds before the first drop falls off its edge. The same 20 × 12 cm rigid card, wrapped in a wipe-clean tablecloth, rests on four plug-together bricks in a tray. One or two extra bricks under both corners of one short end set the slope. At each setting drip water from a dropper held 1 cm above the centre dot and count the drops. Stop when water first falls off the edge or after 30 drops. Dry the roof before every run. Run each setting twice. A dash is a valid result, above all on the level roof.

The child counts drops instead of timing the first drip. A run of 10 cm probably lasts about as long as a child needs to press a stopwatch, so a stopwatch could hardly tell two slopes apart. How many drops each slope takes depends on the cover and still needs a family trial.

The adult cuts the card and the cover in advance and stays close while water is used. The child wraps, builds, drips and counts alone. Large bricks are about 2 cm high. Two small bricks clicked together have the same height. A plastic carrier bag can replace the tablecloth, but all runs compared with each other need the same cover. Reused card and a scrap of tablecloth keep the estimate at CZK 0–50. Follow the [family water guidance](../../guide/langs/en.md) for each trial.

## 📐 Model

The [geometry file](dimensions.yaml) sets the roof, bricks and tray. The model places the roof on the studs with 0, 1 and 2 extra bricks. It measured edge heights of 2.37/2.37, 2.20/4.77 and 2.04/7.06 cm above the tray, with the roof touching the studs at both ends each time. The roof outline cleared the tray walls by at least 3.25 cm in all three settings. The saved scene shows the steepest setting while dry. Static geometry cannot establish the number of drops or whether the roof slips, so the guide shows how to tape the low end to its bricks.

## 🔬 Checked science

- Water clings to the surface of the tarp because different molecules attract each other.[^1]
- On a slope, part of the weight acts along the slope and pulls the water towards the lower edge.[^2] That part is the weight times the sine of the angle, so it grows with the slope.[^3] The textbook models a solid object. The number of drops on a tablecloth is a measurement for the lab.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Catching rain*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *A sloping tarp* and revise the trial instructions.
- Replace the shop citation with a source for force along a slope.
- **v1.1** — Add checked-science sources behind each claim.
- **v1.0** — Introduce *A sloping tarp* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.8 Cohesion and Adhesion in Liquids, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/11-8-cohesion-and-adhesion-in-liquids-surface-tension-and-capillary-action>. "Attractive forces between molecules of different types are called adhesive forces. Such forces cause liquid drops to cling to window panes, for example." Fetched 2026-12-24.

[^2]: 4.5 Normal, Tension, and Other Examples of Forces, College Physics 2e, OpenStax, Resolving Weight into Components and Figure 4.13. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "The force acting parallel to the plane, w∥, causes the object to accelerate down the incline." Fetched 2026-12-24.

[^3]: The same section of College Physics 2e, equation 4.37. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "the magnitudes of the weight components are w∥ = w sin(θ) = mg sin(θ)". Fetched 2026-12-24.
