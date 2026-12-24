# 🍯 Honey race

## 🧪 Family trial

Compare equal half-teaspoon portions of liquid honey from the same jar. Chill one cup in the fridge and warm the other in lukewarm tap water without diluting the honey. Place the two portions side by side on a level, dry plate. Mark the common start with tape on the side. Raise the end nearest the drops with a 4 cm book and time one minute from the tilt. Then slide the book out and lay the plate flat, so the honey slows almost to a stop while the child measures from the common start to the front of each trail. Clean and dry the plate between three paired runs. Keep the bath and chilled cup conditions consistent. Swap the lanes between runs to check for a sideways slope.

Honey usually flows more readily as its temperature rises. Composition and crystals also affect its resistance to flowing. A one-minute trail length compares the two samples under these conditions. It is not a measurement of absolute viscosity. [Review of honey rheology](https://pmc.ncbi.nlm.nih.gov/articles/PMC8391245/) and [measured temperature effects](https://pmc.ncbi.nlm.nih.gov/articles/PMC4745488/).

The child aged 7–12 does the whole race. An adult only prepares the lukewarm bath and checks that the empty plate does not slip. The 35 minutes cover 15 minutes of cooling and warming, during which the support is tried, and three runs with washing of about 6 minutes each. Three runs use one and a half of the two teaspoons in each cup. The remaining half teaspoon is enough for the oldest group's run on a lower book.

## 🏠 Supplies and site

Work over a dry tray on a level indoor table. An adult should prepare only lukewarm tap water and check that the plate rests firmly. Stop and wipe up spilled honey or water. [NHS scald prevention](https://myhv.lgt.nhs.uk/page/accident-prevention/) and [HSE spill guidance](https://www.hse.gov.uk/cleaning/topics/slips.htm). Four teaspoons of pantry honey and tap water are estimated at CZK 5–15. Reuse or borrow the kitchen equipment, book and timer.

## 📐 Model

The [model](scripts/honey_race.py) checks the illustrated [22 × 16 cm plate](dimensions.yaml), support and start line. The plate contacts the tray at 0 cm and the book at 4 cm. The measured 3 cm start inset and 5 cm lane spacing are example placements. All trials use the same positions and plate angle. The static scene and illustrative paths predict no travel distance. Family comparison, physical print proof and child testing remain pending.

## 🔬 Checked science

- Warmer liquids flow more easily than cold ones, because their molecules have more energy and escape each other's pull more readily.[^1] The card's "tiny particles slide past each other" is a simplified picture of that.
- Honey in particular gets thinner as it warms.[^2] The study measured seven honeys from 5 °C to 40 °C, so the lukewarm bath sits inside that range; the card compares trail lengths, not true viscosity.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Two lava flows*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Honey race* and revise the trial instructions.
- **v2.1** — Shorten the Czech room-temperature race challenge to keep the guide on two pages.
- **v2.0** — Replace the lower-support challenge with a ketchup-against-honey race at room temperature.
- **v1.0** — Introduce *Honey race* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.2: Surface Tension and Viscosity, Chemistry LibreTexts (College of the Canyons). <https://chem.libretexts.org/Courses/College_of_the_Canyons/Chem_151:_Preparatory_General_Chemistry_OER/14:_Liquids_Solids_and_Intermolecular_Forces/14.02:_Surface_Tension_and_Viscosity>. "The viscosity of a liquid always decreases as temperature increases. As the molecules acquire more energy, they can escape from their mutual attraction more readily." Fetched 2026-12-15.

[^2]: Rheology of Indian Honey: Effect of Temperature and Gamma Radiation, International Journal of Food Science (via PubMed Central, NIH). <https://pmc.ncbi.nlm.nih.gov/articles/PMC4745488/>. "The viscosity of honey generally decreases with the increase in the temperature." Fetched 2026-12-15.
