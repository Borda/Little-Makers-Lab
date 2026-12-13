# 🏖️ Separating sand and salt

Compare three 30 ml water samples. Leave one plain, add the same level teaspoon of salt to the next two, then add a level teaspoon of clean sand to the third. Compare plain water with salt solution to observe salt's effect. Compare the salt solution with the mixed sample to observe the effect of adding sand.

## 🧪 Family trial

Use a tray at an indoor table. An adult helps measure and handle the water and holds the stable receiving cup while the child pours slowly. Wear safety goggles. Let each sample drain before comparing the paper filters. Rinse the funnel and use a fresh filter and receiver each time. Mark three positions on the plate or put labels alongside and add a drop to each with a rinsed spoon. Allow about 25 minutes for setup and filtering, then let the drops evaporate at room temperature. Check the drops the next day and allow more time if they are still wet. Leave them undisturbed and unheated. Tap water can leave a faint mineral trace, so compare against the control. Use clean play sand and discard it in the bin. Do not taste. Pause and wipe the table if liquid spills. Salt, sand, filters and tap water use under CZK 50 if drawn from existing household supplies. Borrow the plate, cups, funnel, measuring jug, spoon and goggles.

## 📐 Model

The [scene](scripts/sand_separation.py) models a lined funnel with retained sand over a 5.1 cm inside diameter receiving cup and two illustrative dried deposits on a plate. The [dimensions](dimensions.yaml) include a 35 ml receiving envelope, above a nominal dose of 30 ml water. The meshes measured a 2.55 cm seat radius, 0.16 cm between the outlet and the modelled 35.00 ml fill, 0.035 cm of liner clearance and 0.096 cm of minimum sand clearance. The dry deposits fit the plate without overlapping the cup. Filtration speed, amount recovered, drying time, actual print quality and the family trial remain pending.

## 📚 Sources

- [Royal Society of Chemistry, Separating sand and salt by filtering and evaporation](https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article) explains how filtration and evaporation separate the two materials. This card uses small samples, a coffee filter and unheated drying, with plain water and salt solution controls.
- [American Chemical Society, Dissolving and Back Again](https://www.acs.org/education/resources/k-8/inquiryinaction/fifth-grade/chapter-1-investigating-matter-at-the-particle-level/lesson-1-3--dissolving-and-back-again.html) shows how dissolved salt remains after water evaporates overnight.
- [American Chemical Society, Science Safety Tips](https://www.acs.org/education/celebrating-chemistry-editions/2023-ncw/science-safety-tips.html) supports adult supervision, goggles, avoiding tasting and prompt cleanup. See the [family water guidance](../../guide/langs/en.md).

## 📝 Changelog

- **v1.0** — Introduce *Separating sand and salt* with Czech and English instructions, printable illustrations and a 3D assembly model.
