# 🧊 Dissolving sugar

Does a cube dissolve sooner if it is crushed first? The child measures the time until the last visible grain disappears. A cube that has broken apart but still leaves grains on the bottom is still in the running.

## 🧪 Family trial

Use one packet of identical cubes, two matching clear plastic cups and a single batch of room-temperature water. At an indoor table, set each cube on a separate piece of clean paper. Fold one piece around its cube. Ask an adult to press with the back of a teaspoon to contain the fragments. Transfer the whole dose, including loose grains. Repeat a run if any sugar spills.

Time the portions separately. Start a fresh timer at first contact with water, stir gently around the wall once a second without grinding and watch the bottom against a dark surface. Use the same observer and lighting for both cups. Record seconds, rinse and refill to the same depth. Compare the direction and size of the difference in each of three pairs. A tie or a reversal is worth recording. Sugar can crumble on its own and very small grains can be hard to see.

The 25 minutes for ages 7–12 and under CZK 10 for six cubes, tap water and reused paper are planning estimates. Borrow the cups, teaspoon, ruler and clock. No purchase or family trial has been recorded. Allow an extra cube for the optional coarse crush.

## 📐 Model

The [scene](scripts/dissolving_sugar.py) shows the dry portions before timing. The [dimensions](dimensions.yaml) use a 3 cm inner cup radius and a 6.5 cm height. Both meshes passed with 4 cm of water above the 0.2 cm base and 2.3 cm of headroom. The sugar rests within the edges of each paper. Before decorative edge rounding, the 1.6 cm cube and the 125 illustrative pieces each measured 4.096 cm³ in total. The simplified pieces show a change of form. Actual grain size, cube mass, dissolving speed and the visibility of the last grain need a physical trial.

## 📚 Sources

- [The Franklin Institute](https://fi.edu/en/science-and-education/science-recipes/surface-area) suggests testing an intact sugar cube against a crushed one. This version uses only sugar and water, three paired observations and a fixed stirring pace.
- Brevard College explains how exposing more sugar to water speeds up dissolving.[^1] Here an adult presses a wrapped cube with a spoon and the child uses room-temperature water.
- [Carnegie Mellon University’s laboratory safety rules](https://www.cmu.edu/gelfand/k12-educational-resources/super-sleuths/laboratory-safety.html) prohibit eating and drinking and call for immediate spill cleanup. Do not taste the samples. Follow the [family water guidance](../../guide/langs/en.md) for adult supervision.

## 🔬 Checked science

- Granulated sugar dissolves faster than a sugar cube, because it exposes more surface to the water, so a crushed cube may do the same.[^1] The source compares granulated sugar with a cube, not a crushed cube, so the card says "may".
- Dissolving happens at the surface of the sugar, where the water touches it.[^2]
- Small pieces have more surface for their volume than one big piece.[^3] The source shows this with an antacid tablet; the same property applies to sugar.
- Stirring makes sugar dissolve faster, which is why the card fixes one stirring pace for both cups.[^4]

## 📝 Changelog

- **v2.0** — Compare timed pairs of whole and crushed sugar and reverse the order for the last pair.

- **v1.1** — Refresh the sources and supporting notes for *Dissolving sugar*.

- **v1.1** — Add checked-science sources and explain why granulated sugar dissolves faster than a cube.

- **v1.0** — Introduce *Dissolving sugar* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 3.2: Solubility, Chemistry LibreTexts (Brevard College). <https://chem.libretexts.org/Courses/Brevard_College/CHE_104%3A_Principles_of_Chemistry_II/03%3A_Solutions_and_Colloids/3.02%3A_Solubility>. "The packet of granulated sugar exposes far more surface area to the solvent and dissolves more quickly than the sugar cube." Fetched 2026-12-15.

[^2]: 3.2: Solubility, Chemistry LibreTexts (Brevard College). <https://chem.libretexts.org/Courses/Brevard_College/CHE_104%3A_Principles_of_Chemistry_II/03%3A_Solutions_and_Colloids/3.02%3A_Solubility>. "Dissolving is a surface phenomenon, since it depends on solvent molecules colliding with the outer surface of the solute." Fetched 2026-12-15.

[^3]: Surface Area, The Franklin Institute. <https://fi.edu/en/science-and-education/science-recipes/surface-area>. "Small things have more surface area for their volume than larger things do." Fetched 2026-12-15.

[^4]: 3.2: Solubility, Chemistry LibreTexts (Brevard College). <https://chem.libretexts.org/Courses/Brevard_College/CHE_104%3A_Principles_of_Chemistry_II/03%3A_Solutions_and_Colloids/3.02%3A_Solubility>. "Dissolving sugar in water will occur more quickly if the water is stirred." Fetched 2026-12-15.
