# 🟣 Cabbage pH indicator

Compare water, lemon juice and baking soda solution in red cabbage extract and on three strips soaked in the same extract. Use equal amounts of each liquid and a clean spoon for each transfer. Use a white background. Keep some liquid from each test sample separate from the extract for the paper test. Dissolve a quarter teaspoon of baking soda in four teaspoons of water before taking the sample. Note how the water control looks before interpreting the other colours.

## 🧪 Family trial

Use an indoor table, food ingredients only and adult help with water and the zip bag. Put the three filter strips on a white plate while they dry. Drop enough sample to wet a single spot. Choose the same viewing light for all samples and look at the spots just after adding each drop. Do not taste. Pause and wipe the table if liquid spills. The observed colours depend on the cabbage, water, sample concentrations and lighting. The diagram shows illustrative hues. Use a 5 ml measuring teaspoon for the liquid doses. Estimated material cost is under CZK 50 using small quantities from the kitchen and a reused clean zip bag. Borrow the cups, plate, measuring tools and goggles.

## 📐 Model

The [scene](scripts/cabbage_indicator.py) lines up three 4 cm inside diameter cups and their filter strips. The [dimensions](dimensions.yaml) set the 20 ml combined dose and the 2.4 × 4.2 cm strips. The three modelled fills measure 20.00 ml each, with 1.59 cm of liquid and 2.28 cm to the rim. Model checks cover the fill and cup separation, the spot fitting on the strip and the strip clearing the cup. Physical colour, strip drying time, child and print trials are pending.

## 🔬 Checked science

- Red cabbage contains a pigment, an anthocyanin, whose colour changes with acidity.[^1]
- Lemon juice can turn the extract pink or red.[^2] Baking soda solution can turn it blue or green.[^5] The card compares each sample with the water control because the exact hues can vary.
- Red cabbage extract can reveal a dry lemon-juice mark on paper through a local colour change.[^6]
- unable to verify: "That is why red cabbage is cooked with vinegar." No source for the cooking practice was opened.
- Wear goggles during the experiment.[^3] Do not taste any samples.[^4] The family water guidance calls for adult help with the liquids.

## 📚 Sources

- [Australian National University’s cabbage indicator experiment](https://science.anu.edu.au/engagement/science-lab-experiments-home-school/diy-red-cabbage-ph-test) describes blending cabbage with water and explains how the extract changes colour in acid. This card uses a sealed bag for extraction and compares the same three liquids in the extract and on stained coffee filter strips.
- [Carnegie Mellon University’s laboratory safety rules](https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html) require eye protection, prohibit eating and drinking and call for immediate spill cleanup. Do not taste the samples. Follow the [family water guidance](../../guide/langs/en.md) for adult supervision.
- [Loughborough University’s invisible inks activity](https://colourfullife.lboro.ac.uk/invisibleinks.html) dries thin lemon-juice marks on paper and develops them with cabbage extract. This extension uses the extract from the main experiment, compares identical lemon and water strokes on one sheet, and air-dries the paper.

## 📝 Changelog

- **v3.0** — Add a hidden lemon message and a water control revealed with cabbage extract.

- **v2.0** — Add family play and discovery tasks to *Cabbage pH indicator* and revise the trial instructions.

- **v1.2** — Update the sources for cabbage indicators and laboratory safety.

- **v1.2** — Rework the procedure with timed soaking and goggles, correct the minutes, and add checked-science sources.

- **v1.1** — Shorten the English text to fit the printable layout.

- **v1.0** — Introduce *Cabbage pH indicator* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: DIY Red Cabbage pH Test, Australian National University. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/diy-red-cabbage-ph-test>. "Red cabbage contains a natural pigment called anthocyanin. This pigment changes colour when it comes into contact with substances that have different pH levels." Fetched 2026-12-15.

[^2]: DIY Red Cabbage pH Test, Australian National University. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/diy-red-cabbage-ph-test>. "Acidic solutions, such as lemon juice, cause the indicator to turn pink or red." Fetched 2026-12-15.

[^5]: DIY Red Cabbage pH Test, Australian National University. <https://science.anu.edu.au/engagement/science-lab-experiments-home-school/diy-red-cabbage-ph-test>. "Basic solutions, such as bi-carb soda, cause the indicator to turn blue or green." Fetched 2026-12-15.

[^6]: Invisible Inks, Loughborough University. <https://colourfullife.lboro.ac.uk/invisibleinks.html>. "your lemon juice turns red in contact with the indicator" Fetched 2026-12-21.

[^3]: Laboratory Safety for Students, rule 1, Carnegie Mellon University. <https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html>. "You must wear safety glasses or goggles at all times" Fetched 2026-12-15.

[^4]: Laboratory Safety for Students, rule 3, Carnegie Mellon University. <https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html>. "No eating or drinking is ever permitted during an experiment." Fetched 2026-12-15.
