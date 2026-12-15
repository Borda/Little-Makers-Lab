# 🪨 Geological core sample

Can you find a green patch hidden under a blue surface? Predict its whereabouts and take three cores. The clay block changes from place to place. Each cylinder shows the sequence directly beneath its own sampling point. The [rock folding lab](../rock-folds/) follows a visible layer as it bends.

## 🧪 Family trial

Work at a washable indoor table. The adult places the green middle square at a site of their choice and covers it while the child looks away. View the covered block from above. Predict which site will contain green. Place the three bore centres along the middle of the cap, about 1.5, 4.5 and 7.5 cm from the same short edge. At each site, take a vertical core down to the paper with one of three equal pieces cut from a clear straw. Twist and lift the tube. Leave each sample inside its own tube. Keep track of the end that was uppermost. Draw each core from the blue cap downwards and mark any missing layers or smeared boundaries as observations. Compare all three sketches and lift the cap to check the inferred location.

[NASA JPL's core sampling activity](https://www.jpl.nasa.gov/edu/resources/project/explore-rocks-using-core-sampling/) describes pressing and twisting a straw to retrieve a sample. [CERN's playdough activity](https://educational-resources.web.cern.ch/playdough-core-sampling/) uses drawing to record cores and includes lateral variation within a layer. The family version isolates sampling position on one block and uses identical clear tubes to inspect the cores in place. The test can locate a patch at a sampled point. A smaller patch can fall between bores, and soft clay can compress or smear at the edge. Real drilling uses specialist equipment and the model illustrates the information that can be recovered in a core.

Choose soft, ready-to-use modelling clay labelled for the child's age. An adult shortens the straw and checks for smooth ends. If the straw bends or collapses, stop and replace it before trying again. Keep craft supplies away from food, and wash hands after handling the clay. [Health Canada arts and crafts safety](https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html)

Allow 25 minutes for ages 6–12 with an adult. Budget CZK 60–130 for modelling clay, paper and a straw, or reuse supplies. A ruler, scissors and coloured pencils can come from the household. Estimated replacement costs are CZK 40, 100 and 80 respectively. These amounts are planning estimates without a local price check or recorded purchase.

## 📐 Geometry

The [model](scripts/geological_core.py) uses the [dimensions](dimensions.yaml) to assemble two 9 × 3 cm slabs and three 3 × 3 cm middle squares, all 7 mm thick. On the rendered model the green square is at B as one possible layout. Three matching clear tubes next to the block show the samples after extraction.

`make model geological-core` checked layer contact, three unobstructed bores 2.1 cm deep and 1 cm in diameter spaced 3 cm apart, and 0.88 cm cores whose three segments meet. The three matching tubes are 5 cm long, with a 1 cm outside diameter and a 0.88 cm inside diameter. Physical clay recovery, at-home printing and child trials remain pending.

## 🔬 Checked science

- A drill core is a cylinder of rock that shows the layers in the order they lie, from top to bottom.[^1] The straw core in the card copies this order of layers.
- Wash your hands after handling craft materials such as clay.[^2]
- A core shows only the spot below the drill, and engineers drill many times to learn more: unable to verify. Two searches found no source in the allowed kinds that states this directly. The first half follows from the definition of a core, the second half is listed for the family.

## 📝 Changelog

- **v1.2** — Reword the slab and drilling steps, rewrite the layer reason, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Geological core sample* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Drilling, Kansas Geological Survey (GeoKansas, University of Kansas). <https://geokansas.ku.edu/drilling>. "Each core, from top to bottom, contains a section of several different rock layers." Fetched 2026-12-15.

[^2]: Arts and crafts safety, Health Canada. <https://www.canada.ca/en/health-canada/services/home-garden-safety/use-arts-crafts-materials-safely.html>. "Wash your hands thoroughly after crafting." Fetched 2026-12-15.
