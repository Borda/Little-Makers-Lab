# 🌻 Fat detective

## 🧪 Family trial

The full activity suits ages 7–12. Compare one unroasted shelled sunflower seed, a piece of apple about 1 cm across and one drop of water on the same plain, uncoated A5 sheet. The child folds the sheet across, opens it and pencils A, B and C along the near edge. The seed goes above A and the apple above B. The far half closes over them, one hand holds the paper and the back of a spoon presses each bump flat. The child lifts the crumbs off with a napkin, apple first and then the seed with a clean corner, so that no fat is smeared from one mark to the next. Washing hands before the water drop keeps fat off mark C.

Both water and fat let more light through, so a damp mark gives a false result. The first check comes after 20 minutes. The child touches marks B and C and waits another 10 minutes when either still feels cold or wet. Drying time depends on the paper and the room, so the card allows 40 minutes. Compare each mark with adjacent clean paper against the same window. A brown fruit stain does not establish translucency. If the paper tears, stop and compare a fresh sheet using less pressure.

An adult cuts the apple and checks both ingredients for allergies before starting. Keep the seeds away from small children and the samples out of snacks. A younger helper drips the water and watches mark C dry. Estimate for the portions and paper used is CZK 5–20 with reused tools. See [Health Canada's food allergy guidance](https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/food-allergies-intolerances/food-allergies.html).

## 💡 Evidence

The [Australian Science Teachers Association grease spot method](https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf#page=7) compares transmitted light through a sample mark on paper. This household adaptation presses the two samples between paper and includes a drying control on the same sheet. Paper sizing, crushing and sample composition can affect the result. A faint or absent mark does not establish that a sample contains no fat, and the spot size does not measure fat content. The first check at 20 minutes is a design estimate for a family trial.

## 📐 Model

The [geometry](dimensions.yaml) and [Blender setup](scripts/grease_trace.py) show the 21 × 14.8 cm sheet open, before pressing. The seed and the apple rest 5.5 cm apart on the lower half. Position C is empty, because its water drop follows after the solids are gone. The model checks the halves at the fold, the room for each sample and for the drop, and that the 15 cm spoon and the 6 cm cup lie clear of the sheet. It does not predict which mark remains visible.

## 🔬 Checked science

- A translucent spot on paper held to the light shows that fat is present, which is how a greasy stain on a paper bag shows up.[^1]
- Oil or water that soaks into paper fills air gaps, so the spot is easier to see through.[^3] Oil fills the spaces between the fibres and makes the paper more transparent.[^4] Simplified: the comparison picture shows the gaps between fibres enlarged and light as straight arrows.
- A sample that evaporates without leaving a translucent spot holds no fat, so the water mark is the control.[^2]
- Oil makes up about half of the dry weight of a sunflower seed.[^5]
- unable to verify: an apple piece leaves almost no fat. The card does not claim it and asks the child to compare the marks.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Waxed paper*. Set the suggested age to 7–12 instead of 6–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Add a picture guide of 7 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Fat detective* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Clarify the reason with a greasy paper bag example and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for world-space bounding-box measurements.
- **v1.0** — Introduce *Fat detective* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Laboratory notes: Food tests (Grease Spot Test), Australian Science Teachers Association. <https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf>. "Hold the piece of paper bag up to a light source and look for a translucent spot that will indicate that lipids are present." Fetched 2026-12-23.

[^3]: Transparency - A Trick of Light?, Physics Van, University of Illinois. <https://van.physics.illinois.edu/ask/listing/2046>. "if a spot is soaked with oil or water, it fills in some air gaps, making the material more uniform and easier to see through". Fetched 2026-12-23.

[^4]: Treatment Options for Oil Stains on Paper, The Book and Paper Group Annual 26, American Institute for Conservation. <https://cool.culturalheritage.org/coolaic/sg/bpg/annual/v26/bpga26-22.pdf>. "molecules of oil fill the spaces between cellulose fibers". Fetched 2026-12-23.

[^2]: Laboratory notes: Food tests (Grease Spot Test), Australian Science Teachers Association. <https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf>. "the sample applied evaporates without leaving a translucent spot then no lipids are present". Fetched 2026-12-23.

[^5]: Sunflower seeds, Feedipedia, INRAE, CIRAD, AFZ and FAO. <https://www.feedipedia.org/node/40>. "Sunflower seeds are valued for their oil content, which accounts for about 50% of the seed dry weight." Fetched 2026-12-23.
