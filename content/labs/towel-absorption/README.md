# 💧 Towel absorbency

Compare three dry 8 × 8 cm swatches on the same clear cup. Use the same dropper and water, hold the dropper vertically 2 cm above the centre and allow 3 seconds after every drop. The result is the number delivered when the first drop falls from underneath into the cup. A result of **60+** means no drop fell during the first 60 additions and their waiting periods. If two swatches reach 60+, their order is unresolved. Dry the cup between runs with the second sheet of paper towel. The child draws and cuts the paper square, and the adult uses it as the pattern for both cloths. If water misses the centre, runs off an edge or the towel falls into the cup, start that trial again with a fresh dry square.

## 🧪 Method and materials

- This card uses equal squares and counts drops over a cup rim in place of extra hands, compares paper, cotton and microfibre and makes the dose timing and first-drip rule explicit.
- Water can spread along the towel and through its thickness. The first-drip count depends on the fabric structure, thickness and rate of delivery. The card compares individual swatches under its stated conditions. Use fresh pieces from the same towels to see how repeatable the order is. [BioResources study on paper towel absorbency](https://bioresources.cnr.ncsu.edu/resources/dimensional-analysis-of-absorbency-in-paper-towels-a-study-of-three-and-two-dimensional-mechanisms/)
- Work at the kitchen table with a small amount of water and adult help. Use a plastic cup and wipe up spills before continuing. [Family water guidance](../../guide/langs/en.md#-taking-the-workshop-outside)
- Estimated consumables are under CZK 50 using clean offcuts. Reuse a clear plastic cup and borrow a clean medicine dropper, scissors, ruler, watch, pencil and small bowl. These are household-use estimates without purchases.

## 📐 Geometry

The [local model](scripts/towel_absorption.py) measured a 5.00 cm cup opening and a 5.00 cm rim height with `make model towel-absorption`. For all three swatches it verified 8.00 × 8.00 cm dimensions, flat rim contact and 2.00 cm vertical clearance between the centre of the towel and the dropper tip. The sample thicknesses in [dimensions.yaml](dimensions.yaml) are illustrative. After the check, the scene lays the dropper on the table for the opening render. The vector opening shows it held by a hand. The static scene shows placement. The first-drip count and repeatability require physical tests.

## 🔬 Checked science

- Capillary action is the key mechanism that governs how much a paper towel absorbs.[^1]
- Capillary action happens when a liquid sticks to the walls more strongly than it sticks to itself, so narrow gaps between fibres can pull water in.[^2]
- A towel with more pore space absorbs more through its thickness.[^3] The study tested paper towels; cotton and microfibre cloths follow the card's own comparison.

## 📝 Changelog

- **v3.1** — Clarify the explanation and the challenges. Correct the English wording of the link to the next lab.
- **v3.0** — Add a simpler start and a link to *Felt-tip pen chromatography*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Towel absorbency* and revise the trial instructions.
- **v1.2** — Replace inaccessible sources for *Towel absorbency* and update the supporting notes.
- **v1.2** — Add capillary-action sources, drop the 4-H citation and have an adult cut the squares.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Towel absorbency* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dimensional Analysis of Absorbency in Paper Towels, BioResources, North Carolina State University. <https://bioresources.cnr.ncsu.edu/resources/dimensional-analysis-of-absorbency-in-paper-towels-a-study-of-three-and-two-dimensional-mechanisms/>. "Capillary action, or capillarity, is considered the key mechanism and basic theory that governs the absorbency of paper towels" Fetched 2026-12-15.

[^2]: Capillary Action, Chemistry LibreTexts. <https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Supplemental_Modules_(Physical_and_Theoretical_Chemistry)/Physical_Properties_of_Matter/States_of_Matter/Properties_of_Liquids/Capillary_Action>. "Capillary action only occurs when the adhesive forces are stronger than the cohesive forces" Fetched 2026-12-15.

[^3]: Dimensional Analysis of Absorbency in Paper Towels, BioResources, North Carolina State University. <https://bioresources.cnr.ncsu.edu/resources/dimensional-analysis-of-absorbency-in-paper-towels-a-study-of-three-and-two-dimensional-mechanisms/>. "three-dimensional absorbency is highly correlated with porosity" Fetched 2026-12-15.
