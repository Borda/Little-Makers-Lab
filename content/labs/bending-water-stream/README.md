# 💧 Bending a water stream

Compare the same plastic comb before and after rubbing it on dry wool. Unlike *Static electricity with a comb*, watch a continuous stream and count its sideways shift on a paper target. The target hangs behind the stream, so the squares give an apparent shift and not calibrated millimetres.

## 🧪 Family trial

Use a kitchen sink with a swivel tap, a dry rim and a dry wall behind it. The spout must end at least 13 cm above the rim so that the stream passes the whole target. The adult turns the spout aside, because a pipe directly behind the stream hides the zero line. The adult also tapes up the target and runs a thin, steady, cold stream. Stop if the target, the comb or the floor becomes wet. Never bring powered equipment to the sink.

1. Take the comb away. From one spot and with one eye closed, line the stream up with the upright line on the target. This is zero. With both eyes open the near stream or the far line looks double.
2. Point the end of the unrubbed comb straight at the stream and stop when it covers the dot 2 cm beside the line. Pointing at the stream keeps the distance the same from front to back. Count the squares on the lower row, 5 cm below the comb. A shift with an unrubbed comb means that it was already charged, for example from hair.
3. Take the comb away and check zero again. Rub its end ten times on dry wool and repeat the reading. Do this twice. The unrubbed trial comes first, so the comb does not need to lose its charge between trials.

If the stream does not return to zero, move your head back to the first spot before you go on. A dry day may help. The size of the shift in household conditions remains unverified.

Supplies cost about CZK 0 with a borrowed comb and scarf and reused squared paper. Without squared paper, an adult can rule 5 mm squares on plain paper. Allow 20 minutes, about 8 for the target and 12 for the three trials.

## 📐 Geometry

The [model](scripts/bending_water_stream.py) checks the 12 cm target with its line, row and dot, the 2 cm gap between the comb end and the stream, a clear view past the tap pipe, and dry support for the comb. It shows the state before the test and does not calculate the electrostatic effect. All sink and tap dimensions are representative.

## 🔬 Checked science

- A charged comb can attract a stream.[^water-comb]
- The charge of the comb brings the opposite charge into the nearby water, and the two attract. The source weighs this against the turning of water molecules and finds induction much stronger.[^water-charge]
- Rubbing two materials together separates charge.[^rubbing]
- Unlike charges attract.[^attraction]
- Static electric attraction can make cling film stick.[^cling-film]

## 📝 Changelog

- **v3.1** — Give the unrubbed comb equal numbers of both charges.
- **v3.0** — Add a simpler start and a link to *Paper clip on water*. Set the suggested age to 7–12 instead of 9–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.1** — Clarify the adult water handoff and where to read the stream displacement.
- **v2.0** — Add family play and discovery tasks to *Bending a water stream* and revise the trial instructions.
- **v1.0** — Introduce *Bending a water stream* as a Czech and English activity card with illustrations, a checked 3D model.

[^water-comb]: Bending Water, QuickStarts, University of Regina. <https://www.cmste.uregina.ca/Quickstarts/pdf/bendingwater.pdf#page=1>. "the neutral water was attracted to the charged object and moved towards it." Fetched 2026-12-24.

[^water-charge]: Answer #337, University of Maryland lecture demonstration, archived by the University of Iowa, p. 1. <https://instructional-resources.physics.uiowa.edu/sites/instructional-resources.physics.uiowa.edu/files/2024-12/University%2520of%2520Maryland%2520QOTW%2520Answer%2520%23337_2.pdf>. "the charged rod induces the opposite charge into the water in the region of the rod" Fetched 2026-12-24.

[^rubbing]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "Charges in atoms and molecules can be separated—for example, by rubbing materials together." Fetched 2026-12-24.

[^attraction]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "Like charges repel, whereas unlike charges attract." Fetched 2026-12-24.

[^cling-film]: Static Electricity and Charge: Conservation of Charge, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge>. "What makes plastic wrap cling? Static electricity." Fetched 2026-12-24.
