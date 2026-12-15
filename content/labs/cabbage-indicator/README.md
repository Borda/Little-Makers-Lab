# 🟣 Cabbage pH indicator

Compare water, lemon juice and baking soda solution in red cabbage extract and on three strips soaked in the same extract. Use equal amounts of each liquid and a clean spoon for each transfer. Use a white background. Keep some liquid from each test sample separate from the extract for the paper test. Dissolve a quarter teaspoon of baking soda in four teaspoons of water before taking the sample. Note how the water control looks before interpreting the other colours.

## 🧪 Family trial

Use an indoor table, food ingredients only and adult help with water and the zip bag. Put the three filter strips on a white plate while they dry. Drop enough sample to wet a single spot. Choose the same viewing light for all samples and look at the spots just after adding each drop. Do not taste. Pause and wipe the table if liquid spills. The observed colours depend on the cabbage, water, sample concentrations and lighting. The diagram shows illustrative hues. Use a 5 ml measuring teaspoon for the liquid doses. Estimated material cost is under CZK 50 using small quantities from the kitchen and a reused clean zip bag. Borrow the cups, plate, measuring tools and goggles.

## 📐 Model

The [scene](scripts/cabbage_indicator.py) lines up three 4 cm inside diameter cups and their filter strips. The [dimensions](dimensions.yaml) set the 20 ml combined dose and the 2.4 × 4.2 cm strips. The three modelled fills measure 20.00 ml each, with 1.59 cm of liquid and 2.28 cm to the rim. Model checks cover the fill and cup separation, the spot fitting on the strip and the strip clearing the cup. Physical colour, strip drying time, child and print trials are pending.

## 🔬 Checked science

- Red cabbage contains a pigment, an anthocyanin, whose colour changes with acidity.[^1]
- Acid gives pink or dark red, the middle gives violet and a base gives blue, then blue-green and green-yellow.[^2] The handout's colours are approximate pH bands for its own juice; the card's "redder in lemon, bluer in baking soda" follows that order, and real hues depend on the cabbage and the amounts.
- unable to verify: "That is why red cabbage is cooked with vinegar." No source for the cooking practice was opened.
- unable to verify: goggles, adult help and no tasting. The American Chemical Society safety page cited below blocks automated reading, so it was not opened.

## 📚 Sources

- [American Chemical Society, Red Cabbage Indicator](https://www.acs.org/education/activities/red-cabbage-indicator.html) shows cold extraction in a closed bag and describes the pigment's response to acids and bases. This card uses small samples of three kitchen ingredients.
- [American Chemical Society, Chemistry Color Changers](https://www.acs.org/education/whatischemistry/adventures-in-chemistry/experiments/chemistry-color-changers.html) demonstrates applying cabbage pigment and a test liquid to paper. This card uses separate stained coffee filter strips and baking soda solution.
- [American Chemical Society, Science Safety Tips](https://www.acs.org/education/celebrating-chemistry-editions/2023-ncw/science-safety-tips.html) supports adult supervision, goggles and avoiding tasting. See the [family water guidance](../../guide/langs/en.md).

## 📝 Changelog

- **v1.2** — Rework the procedure with timed soaking and goggles, correct the minutes, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cabbage pH indicator* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Red Cabbage Lab: Acids and Bases, Stanford University outreach handout. <http://www.stanford.edu/~ajspakow/downloads/outreach/ph-student-9-30-09.pdf>. "see a color change produced by a pigment called flavin (an anthocyanin) in red cabbage". Fetched 2026-12-15.

[^2]: Red Cabbage Lab: Acids and Bases (colour row of the pH table, acid pH 1 to 4 first, pH 8 to 12 last), Stanford University outreach handout. <http://www.stanford.edu/~ajspakow/downloads/outreach/ph-student-9-30-09.pdf>. "Pink Dark Red Violet Blue Blue- Green Green- Yellow". Fetched 2026-12-15.
