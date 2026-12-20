# 🌻 Fat detective

## 🧪 Family trial

Compare one unroasted shelled sunflower seed, a piece of apple about 1 cm across and one drop of water on the same plain, uncoated A5 sheet. Mark three separated positions in pencil. Press the two solid samples through the folded paper with the back of a spoon, then remove them. Dab the water at the third position and use it as the drying control. After 20 minutes, wait longer if the control still looks wet. Compare each area with adjacent clean paper against the same indirect window light. A dark front-lit fruit stain does not establish translucency. If the paper tears, stop and compare a fresh sheet using less pressure.

An adult cuts the apple and checks both ingredients and possible cross-contact before starting. Keep the samples out of snacks and use a clean, flat kitchen table. Estimate for the portions and paper used is CZK 5–20 with reused tools. See [Health Canada's food allergy guidance](https://www.canada.ca/en/health-canada/services/food-nutrition/food-safety/food-allergies-intolerances/food-allergies.html).

## 💡 Evidence

The [Australian Science Teachers Association grease spot method](https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf#page=7) compares transmitted light through a sample mark on paper. This household adaptation presses the two samples between paper and includes a drying control on the same sheet. Paper sizing, crushing and sample composition can affect the result. A faint or absent mark does not establish that a sample contains no fat, and the spot size does not measure fat content. The first check at 20 minutes is a design estimate for a family trial.

## 📐 Model

The [geometry](dimensions.yaml) and [Blender setup](scripts/grease_trace.py) show the 21 × 14.8 cm sheet open and all three sample positions 5.5 cm apart across the lower half. They check the folded alignment and how the samples fit with clear space between them. The 3D view depicts the position of each sample rather than a prediction of which spot remains visible.

## 🔬 Checked science

- A translucent spot on paper held to the light shows that fat is present, which is how a greasy stain on a paper bag shows up.[^1] The source is a school test for fats; it gives the test, not an explanation of why the spot lets light through, so the card only says the fat stays in the paper.
- A drop of water evaporates and leaves no translucent spot, so the water mark is the control.[^2]
- unable to verify: a sunflower seed contains fat and an apple piece leaves almost none. No source for this was opened.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Fat detective* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Clarify the reason with a greasy paper bag example and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for world-space bounding-box measurements.
- **v1.0** — Introduce *Fat detective* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Laboratory notes: Food tests (Grease Spot Test), Australian Science Teachers Association. <https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf>. "Hold the piece of paper bag up to a light source and look for a translucent spot that will indicate that lipids are present." Fetched 2026-12-15.

[^2]: Laboratory notes: Food tests (Grease Spot Test), Australian Science Teachers Association. <https://asta.edu.au/wp-content/uploads/2025/11/AIS-Laboratory-notes-Food-tests.pdf>. "the sample applied evaporates without leaving a translucent spot then no lipids are present". Fetched 2026-12-15.
