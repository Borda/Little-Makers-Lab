# 🏖️ Separating sand and salt

Compare three 30 ml water samples. Leave one plain, add the same level teaspoon of salt to the next two, then add a level teaspoon of clean sand to the third. Compare plain water with salt solution to observe salt's effect. Compare the salt solution with the mixed sample to observe the effect of adding sand.

## 🧪 Family trial

Use a tray at an indoor table. An adult helps measure and handle the water and holds the stable receiving cup while the child pours slowly. Wear safety goggles. Let each sample drain before comparing the paper filters. Rinse the funnel and use a fresh filter and receiver each time. Mark three positions on the plate or put labels alongside and add a drop to each with a rinsed spoon. Allow about 25 minutes for setup and filtering, then let the drops evaporate at room temperature. Check the drops the next day and allow more time if they are still wet. Leave them undisturbed and unheated. Tap water can leave a faint mineral trace, so compare against the control. Use clean play sand and discard it in the bin. Do not taste. Pause and wipe the table if liquid spills. Salt, sand, filters and tap water use under CZK 50 if drawn from existing household supplies. Borrow the plate, cups, funnel, measuring jug, spoon and goggles.

## 📐 Model

The [scene](scripts/sand_separation.py) models a lined funnel with retained sand over a 5.1 cm inside diameter receiving cup and two illustrative dried deposits on a plate. The [dimensions](dimensions.yaml) include a 35 ml receiving envelope, above a nominal dose of 30 ml water. The meshes measured a 2.55 cm seat radius, 0.16 cm between the outlet and the modelled 35.00 ml fill, 0.035 cm of liner clearance and 0.096 cm of minimum sand clearance. The dry deposits fit the plate without overlapping the cup. Filtration speed, amount recovered, drying time, actual print quality and the family trial remain pending.

## 📚 Sources

- [Royal Society of Chemistry, Separating sand and salt by filtering and evaporation](https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article) explains how filtration and evaporation separate the two materials. This card uses small samples, a coffee filter and unheated drying, with plain water and salt solution controls.
- [Indiana University’s Growing Crystals activity](https://igws.iu.edu/outreach/lesson_plans/growing.html) describes how to grow salt crystals in a shallow dish. The drops in this activity may dry sooner. Check the next day and wait longer if needed.
- [Carnegie Mellon University’s laboratory safety rules](https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html) require eye protection, prohibit eating and drinking and call for immediate spill cleanup. Do not taste the samples. Follow the [family water guidance](../../guide/langs/en.md) for adult supervision.

## 🔬 Checked science

- Sand that does not dissolve can be separated from salt that does by filtering the mixture and evaporating the filtrate to get the salt back.[^1] The card dries the drops at room temperature, not over a flame as the school experiment does.
- Sand stays in the filter paper while the salt solution runs through.[^2] The cause on the card, that the filter holes are smaller than the sand grains and bigger than the dissolved salt particles, is `unable to verify` (no readable source found for pore size).
- Salt stays behind when the water of the solution dries.[^3]
- Wear eye protection for the experiment.[^4] Not tasting the samples is a precaution of this card, not a sourced fact.

## 📝 Changelog

- **v2.1** — Clarify adult handling of sample cups and filter setup.

- **v2.0** — Add family play and discovery tasks to *Separating sand and salt* and revise the trial instructions.

- **v1.1** — Cite Indiana University for salt crystallisation and Carnegie Mellon for laboratory safety.

- **v1.1** — Add goggles to the steps, reword the prediction and reason, and add checked-science sources.

- **v1.0** — Introduce *Separating sand and salt* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Task students to separate an insoluble material from a soluble one in this experiment using sand and salt" Fetched 2026-12-15.

[^2]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "the damp sand in the filter paper can be transferred to another sheet of dry filter paper" Fetched 2026-12-15.

[^3]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Turn off the Bunsen burner and let the damp salt dry in the dish." Fetched 2026-12-15.

[^4]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Wear eye protection throughout this experiment." Fetched 2026-12-15.
