# 🪨 Geological core sample

Can you find a green patch hidden under a blue surface? Predict its whereabouts and take three cores. The clay block changes from place to place. Each cylinder shows the sequence directly beneath its own sampling point. The [rock folding lab](../rock-folds/) follows a visible layer as it bends.

## 🧪 Family trial

Work at a washable indoor table. The child starts with one ball of clay about 35 mm across in each of four colours, shapes them and cuts a 2 cm strip from the long side of an A4 sheet. The rest of the sheet, folded in half, lies under the model. While the child looks away, the adult places the three middle squares in a secret order between the slabs. The adult then wraps the strip round the sides, because the green edge would otherwise show from the side. The child looks from above, divides the cap into three 3 cm parts and marks a bore in the middle of each, about 1.5, 4.5 and 7.5 cm from the same short edge. The child predicts the site with green and starts there. One hand steadies the model. The other pushes a piece of clear straw down to the paper, turns it once and lifts it. Each core stays in its own piece. Draw the colours from the blue cap downwards and record missing layers or smeared boundaries as observations. Taking off the strip at the end shows where green really was.

[CERN’s playdough activity](https://educational-resources.web.cern.ch/playdough-core-sampling/) uses transparent straws to extract cores and drawings to record them. Here the child pushes and turns the straw to retrieve a sample. The family version isolates sampling position on one block and uses identical clear tubes to inspect the cores in place. The test can locate a patch at a sampled point. A smaller patch can fall between bores, and soft clay can compress or smear at the edge. Real drilling uses specialist equipment and the model illustrates the information that can be recovered in a core.

Choose soft, ready-to-use modelling clay labelled for the child's age. An adult cuts the straw into four 5 cm pieces beforehand and smooths the ends. Three are for the test. The fourth is for the oldest challenge or replaces a bent piece. If a straw bends or collapses, stop and replace it. Keep craft supplies away from food, and wash hands after handling the clay.

Allow 30 minutes for ages 7–12: about 15 for shaping and cutting, 5 for hiding and marking and 10 for drilling and drawing. The adult only prepares the straws and hides the squares. Budget CZK 60–130 for modelling clay, paper and a straw, or reuse supplies. A ruler, scissors and coloured pencils can come from the household. Estimated replacement costs are CZK 40, 100 and 80 respectively. These amounts are planning estimates without a local price check or recorded purchase.

## 📐 Geometry

The [model](scripts/geological_core.py) uses the [dimensions](dimensions.yaml) to assemble two 9 × 3 cm slabs and three 3 × 3 cm middle squares, all 7 mm thick. The strip hides the middle layer. The opening shows one core taken at A, the marks at B and C and two empty tubes, so it does not give the answer away.

`make model geological-core` checked layer contact, a 2 cm strip that covers the middle layer and is long enough to overlap itself, three unobstructed bores 2.1 cm deep and 1 cm in diameter spaced 3 cm apart, and a 0.88 cm core whose three segments meet. The three matching tubes are 5 cm long, with a 1 cm outside diameter and a 0.88 cm inside diameter. Physical clay recovery, at-home printing and child trials remain pending.

## 🔬 Checked science

- A drill core is a cylinder of rock that shows the layers in the order they lie, from top to bottom.[^1] The straw core in the card copies this order of layers.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Grain size sieves*. Set the suggested age to 7–12 instead of 6–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Geological core sample* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.2** — Replace inaccessible sources for *Geological core sample* and update the supporting notes.
- **v1.2** — Reword the slab and drilling steps, rewrite the layer reason, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Geological core sample* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Drilling, Kansas Geological Survey (GeoKansas, University of Kansas). <https://geokansas.ku.edu/drilling>. "Each core, from top to bottom, contains a section of several different rock layers." Fetched 2026-12-15.
