# 🟣 Cabbage pH indicator

Compare water, lemon juice and baking soda solution in purple red cabbage water and on three filter strips dyed in the same water. One, two or three dots pair each sample with its cup and its strip, so two clear liquids cannot be mixed up. Each cup gets one teaspoon of sample. Each strip gets one tap from its own cotton bud. Dissolve a quarter teaspoon of baking soda in four teaspoons of water before the test. Look at the water sample first and judge the other colours against it. The opening and the step pictures show the setup before the result.

## 🧪 Family trial

Use an indoor table and food ingredients only. The child tears, squeezes, spoons and compares. An adult stays at the table, keeps goggles on everyone and wipes up spills. The zip bag hangs in a glass with its edge folded over the rim, so one child can fill it and spoon from it without a second pair of hands. Squeeze the closed bag flat on the table until the water is dark purple. Hold each 3 × 6 cm strip by its dotted end, dip it and let it drip before it goes on the plate. The strips dry for about 30 minutes while the child fills the cups and compares them. If a strip is still wet, wait longer, because a wet strip lets the spots run. Look at the spots just after each tap. Do not taste. The observed colours depend on the cabbage, water, sample concentrations and lighting. Estimated material cost is under CZK 50 using small quantities from the kitchen and a reused clean zip bag. Borrow the cups, glass, plate, measuring tools and goggles.

## 📐 Model

The [scene](scripts/cabbage_indicator.py) sets out six cups of 4 cm inside diameter and a white plate 17 cm across. The [dimensions](dimensions.yaml) give 15 ml of purple water in each front cup and 20 ml of sample in each back cup. The modelled fills measure 15.00 ml at 1.21 cm and 20.00 ml at 1.61 cm. After one more teaspoon, 2.26 cm remain to the rim of a front cup. The three 3 × 6 cm strips lie 0.58 cm inside the edge of the flat plate well. Checks cover the fills, the added spoonful, the distance between cups, the plate and a 1.5 cm wet spot on each strip. The dots and purple colour are examples. Physical colour, strip drying time, child and print trials are pending.

## 🔬 Checked science

- Red cabbage contains a pigment, an anthocyanin, whose colour changes with acidity.[^1]
- Lemon juice can turn the extract pink or red.[^2] Baking soda solution can turn it blue or green.[^5] The card compares each sample with the water control because the exact hues can vary.
- Red cabbage extract can reveal a dry lemon-juice mark on paper through a local colour change.[^6]
- unable to verify: why red cabbage is cooked with vinegar. No allowed source for the cooking practice was opened, so the card only asks about the colour of red cabbage at lunch.
- Wear goggles during the experiment.[^3] Do not taste any samples.[^4] The family water guidance calls for an adult nearby.

## 📚 Sources

- [Australian National University’s cabbage indicator experiment](https://science.anu.edu.au/engagement/science-lab-experiments-home-school/diy-red-cabbage-ph-test) describes blending cabbage with water and explains how the extract changes colour in acid. This card uses a sealed bag for extraction and compares the same three liquids in the purple water and on dyed coffee filter strips.
- [Carnegie Mellon University’s laboratory safety rules](https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html) require eye protection, prohibit eating and drinking and call for immediate spill cleanup. Do not taste the samples. Follow the [family water guidance](../../guide/langs/en.md) for adult supervision.
- [Loughborough University’s invisible inks activity](https://colourfullife.lboro.ac.uk/invisibleinks.html) dries thin lemon-juice marks on paper and develops them with cabbage extract. This extension uses the extract from the main experiment, compares identical lemon and water strokes on one sheet, and air-dries the paper.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Bicarbonate and vinegar bubbles*. Set the time to 45 minutes instead of 40. Redraw the illustrations in the shared style. Add a picture guide of 8 steps. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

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
