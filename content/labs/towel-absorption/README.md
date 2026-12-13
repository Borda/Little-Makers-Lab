# 💧 Towel absorbency

Compare three dry 8 × 8 cm swatches on the same clear cup. Use the same dropper and water, hold the dropper vertically 2 cm above the centre and allow 3 seconds after every drop. The result is the number delivered when the first drop falls from underneath into the cup. A result of **60+** means no drop fell during the first 60 additions and their waiting periods. If two swatches reach 60+, their order is unresolved. Dry the cup between runs. If water misses the centre, runs off an edge or the towel falls into the cup, start that trial again with a fresh dry square.

## 🧪 Method and materials

- [Colorado State University Extension’s 4-H investigation](https://co4h.colostate.edu/wp-content/uploads/2021/11/4-H_After_School_PaperTowelInvestigation.pdf) uses equal paper squares and counts drops over a container. This card uses a cup rim in place of extra hands, compares paper, cotton and microfibre and makes the dose timing and first-drip rule explicit.
- Water can spread along the towel and through its thickness. The first-drip count depends on the fabric structure, thickness and rate of delivery. The card compares individual swatches under its stated conditions. Use fresh pieces from the same towels to see how repeatable the order is. [BioResources study on paper towel absorbency](https://bioresources.cnr.ncsu.edu/resources/dimensional-analysis-of-absorbency-in-paper-towels-a-study-of-three-and-two-dimensional-mechanisms/)
- Work at the kitchen table with a small amount of water and adult help. Use a plastic cup and wipe up spills before continuing. [Family water guidance](../../guide/langs/en.md#-taking-the-workshop-outside)
- Estimated consumables are under CZK 50 using clean offcuts. Reuse a clear plastic cup and borrow a clean medicine dropper, scissors, ruler, watch and pencil. These are household-use estimates without purchases.

## 📐 Geometry

The [local model](scripts/towel_absorption.py) measured a 5.00 cm cup opening and a 5.00 cm rim height with `make model towel-absorption`. For all three swatches it verified 8.00 × 8.00 cm dimensions, flat rim contact and 2.00 cm vertical clearance between the centre of the towel and the dropper tip. The sample thicknesses in [dimensions.yaml](dimensions.yaml) are illustrative. The static scene shows placement. The first-drip count and repeatability require physical tests.

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Towel absorbency* with Czech and English instructions, printable illustrations and a 3D assembly model.
