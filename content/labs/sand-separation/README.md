# 🏖️ Separating sand and salt

Compare three 30 ml water samples. Sample A is plain water. Samples B and C each get the same level teaspoon of salt, and C also gets a level teaspoon of clean sand. A and B differ only in salt, B and C only in sand. The child guesses what slips through the filter, then circles the letters where a trace should appear on a dark plate overnight.

## 🧪 Family trial

The child does every step with an adult at the table. Work on a tray indoors and wear safety goggles.

- Six cups stand in two rows marked A, B and C. The back row holds the samples and the front row receives the filtered water, so clear liquids are never mixed up.
- Measure 30 ml with a jug or as six level 5 ml teaspoons. Stir the salt until no grains remain before adding the sand. Undissolved salt would stay in the filter.
- Stand the lined funnel in the front cup, hold the cup with one hand and pour with the other. Use a fresh filter and a rinsed funnel each time. The fourth filter is a spare for a torn or blocked one. Stir C again just before pouring so that the sand leaves the cup.
- Put one drop of each filtered sample on the plate above its letter. Rinse the spoon and shake it off between samples. Look again next morning and wait until evening if a drop is still wet.
- Allow about 25 minutes, then leave the plate alone overnight. Compare every trace with the plain water in A.
- Do not taste. Stop if water spills and wipe the table and floor at once. Put the sand and filters in the bin.
- For the older challenge the child chooses sample B or C and compares one drop with three drops placed together.

Salt, sand, filters and tap water cost under CZK 50 from household supplies. Borrow the plate, cups, funnel, measuring jug, spoon, tray and goggles.

## 📐 Model

The [scene](scripts/sand_separation.py) shows the setup before the first pour, with an unused filter and a clean plate, so the opening keeps the result open. It models three marked cups, a fourth cup with the lined funnel, and a 16 cm plate behind its lettered strip. The [dimensions](dimensions.yaml) use straight cups with a 6.8 cm inside diameter and 7.5 cm height, and an 11 cm funnel. `make model sand-separation` measured a 3.40 cm seat radius, 1.08 cm between the outlet and a 35 ml fill, and 0.035 cm of liner clearance. The filter stands 0.9 cm above the funnel. Filtering speed, visible traces, drying time and child use still need a physical trial.

## 📚 Sources

- [Royal Society of Chemistry, Separating sand and salt by filtering and evaporation](https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article) describes the class experiment. This card uses small samples, a coffee filter and unheated drying, with plain water and salt solution controls.
- [Indiana University’s Growing Crystals activity](https://igws.iu.edu/outreach/lesson_plans/growing.html) describes how to grow salt crystals in a shallow dish. The drops in this activity may dry sooner.
- [Carnegie Mellon University’s laboratory safety rules](https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html) require eye protection, prohibit eating and drinking and call for immediate spill cleanup. Follow the [family water guidance](../../guide/langs/en.md) for adult supervision.

## 🔬 Checked science

- Sand that does not dissolve can be separated from salt that does by filtering the mixture and evaporating the filtrate.[^1] The card dries drops at room temperature, not over a flame as the school experiment does.
- Filter paper has tiny holes. Larger pieces stay behind and smaller ones pass, including what is dissolved.[^2] The source describes laboratory filter paper and muddy water. The card applies the same cause to a coffee filter, sand and salt.
- A solution cannot be separated by filtration because its dissolved particles are atoms, ions or molecules.[^5]
- Salt stays behind when the water of the solution dries.[^3]
- Wear eye protection for the experiment.[^4] Not tasting the samples is a precaution of this card, not a sourced fact.
- The card gives no reason for a filter that stops dripping. Lifting the funnel is a practical tip for the trial.

## 📝 Changelog

- **v3.1** — Clarify the supplies and the troubleshooting. Correct the English wording of the question, the explanation and steps 3 and 4.

- **v3.0** — Add a simpler start and a link to *Starch from a potato*. Redraw the illustrations in the shared style. Add a picture guide of 7 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.1** — Clarify adult handling of sample cups and filter setup.

- **v2.0** — Add family play and discovery tasks to *Separating sand and salt* and revise the trial instructions.

- **v1.1** — Cite Indiana University for salt crystallisation and Carnegie Mellon for laboratory safety.

- **v1.1** — Add goggles to the steps, reword the prediction and reason, and add checked-science sources.

- **v1.0** — Introduce *Separating sand and salt* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Task students to separate an insoluble material from a soluble one in this experiment using sand and salt" Fetched 2026-12-15.

[^2]: Filtering muddy water, Johnstone’s triangle, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/separating-mixtures/filtering-muddy-water-johnstones-triangle-11-14-years/4023941.article>. "Filter paper contains a large number of tiny holes. Anything larger than these holes can be separated from a mixture" Fetched 2026-12-23.

[^5]: 9.1: Solutions, Chemistry LibreTexts, University of South Carolina Upstate. <https://chem.libretexts.org/Courses/University_of_South_Carolina__Upstate/USC_Upstate:_CHEM_U109_-_Chemistry_of_Living_Things_(Mueller)/09:_Solutions/9.1:_Solutions>. "Cannot be separated by filtration" Fetched 2026-12-23.

[^3]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Turn off the Bunsen burner and let the damp salt dry in the dish." Fetched 2026-12-15.

[^4]: Separating sand and salt by filtering and evaporation, Royal Society of Chemistry (RSC Education). <https://edu.rsc.org/experiments/separating-sand-and-salt-by-filtering-and-evaporation/386.article>. "Wear eye protection throughout this experiment." Fetched 2026-12-15.
