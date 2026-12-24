# 🥛 Equally sweet juice

Ages 7–12; an adult only pours the syrup into a bowl, about 25 minutes. Which two of three glasses of syrup and water, 1 + 4, 2 + 8 and 2 + 4 spoons, will have the same colour and taste? The child sets a guess, mixes all three with one spoon size and compares colour from the side and taste. The idea is ratio: two recipes with the same share of syrup match even though one holds twice as much liquid. The closest lab is [Painter's swatch](../colour-mixing/README.md), which adds drops of one paint to another and watches the shade shift step by step. Here the amounts of both liquids change together and the child compares what stays the same, so the learning goal is ratio and proportion, not a colour gradient. [Mixing cold and warm water](../mixing-water/README.md) also blends two liquids, but it measures temperature.

## 🧪 Family trial

Use a kitchen table indoors. Provide 200 ml of fruit syrup with a strong colour, 500 ml of drinking water, one white A4 card sheet, three identical clear glasses of about 2 dl and 6 cm across, two bowls, two tablespoons of 15 ml, three teaspoons, a pencil and a ruler. The recipes use 5 spoons of syrup and 16 of water, or 20 with the last challenge. The rest keeps the bowls deep enough to scoop a full spoon.

1. Fold the top half of the sheet down and rub the fold. Write 1 + 4, 2 + 8 and 2 + 4 just below the fold, then open the sheet and stand it up as a tent. Stand one glass under each label.
2. Scoop 4, 8 and 4 level tablespoons of water from the first bowl. Mark the two mixes expected to match with a cross in the table.
3. An adult pours syrup into the second bowl. With the clean tablespoon the child adds 1, 2 and 2 level spoons.
4. Stir each glass from the bottom with its own teaspoon. Look from the side at the white tent, not from above. Taste a little from each teaspoon, mark the two that match and compare with the guess.

Keep the glass type, the spoon, the water and the white backdrop the same. The depth of liquid changes the colour seen from above, so the card tells the child to look from the side. The child holds the guess, the colours and the tasting as separate pieces of evidence.

**Why it matches.** Syrup spreads through the water. When each spoon of syrup meets the same number of spoons of water, the mix is thinned by the same amount, whatever the total volume. A larger glass of the same recipe has more liquid but the same colour and sweetness. This is the reasoning in the card. The sweetness and colour of a particular syrup were not measured; they are expected from dilution and need a physical trial.

**Safety.** The mixtures are drinks, so use clean glasses, drinking water and clean spoons, and taste only a small amount from each glass's own teaspoon. Check the syrup label for allergens before tasting. Strongly recommend adult help with the water and the sticky syrup, and wipe spills at once. These are design choices, not copied from a source.

**Estimated budget.** About CZK 25 for one bottle of syrup, since the lab pours out 200 ml, uses roughly 75 ml and leaves the rest to drink. Glasses, spoons, paper and pencil are reused. This is a planning estimate with no price survey.

**Sources.** No external source was consulted for the design. The ratio reasoning is general dilution. The depth and viewing advice is a design choice, not a measured result.

## 📐 Geometry

The [model](scripts/equal_strength_juice.py) reads [centimetres and millilitres](dimensions.yaml). Running `make model equal-strength-juice` measured the following for 15 ml tablespoons and glasses 6 cm across inside.

| Recipe (spoons of syrup + water) | Water only (ml) | Water depth at start (cm) | Mixed volume (ml) | Mixed depth (cm) | Room to the rim (cm) | Syrup share  |
| -------------------------------- | --------------- | ------------------------- | ----------------- | ---------------- | -------------------- | ------------ |
| 1 + 4                            | 60              | 2.12                      | 75                | 2.65             | 6.05                 | 1/5 = 0.200  |
| 2 + 8                            | 120             | 4.24                      | 150               | 5.31             | 3.39                 | 2/10 = 0.200 |
| 2 + 4                            | 60              | 2.12                      | 90                | 3.18             | 5.52                 | 2/6 = 0.333  |

- The first two recipes share one syrup fraction, and the second is the first doubled. The third has a larger fraction. The model refuses any other combination.
- The water alone is at least 2 cm deep in each glass, so a colour can be read from the side. The fullest glass keeps 3.39 cm below the rim for stirring.
- The A4 sheet, folded into a tent 21 cm wide and 14.3 cm high, holds the three glasses across 19.9 cm. Each label is 4.4 cm wide and sits 10.8 to 12.2 cm up, clear of the 9 cm glass rim and below the 14.3 cm top.
- The spoon bowl is 5.5 × 3.5 cm and 1.49 cm deep, and holds 14.96 ml. It fits the glass opening of 6 cm.
- The render shows the start, with only the water poured, so the picture does not reveal the result.

The checks establish static fit and volume arithmetic. The look from the side, the sweetness of the mixtures, how well a child levels a spoon and completion by a child need a physical trial. No physical trial or family results are recorded.

## 🔬 Checked science

- Diluting a solution means adding solvent, which lowers its concentration.[^1] The card says "thins" and gives no sweetness number, because a fruit syrup is a mixture, not one measured chemical.
- When the same amount of dissolved material is spread in more solvent, the solution is more dilute, so 2 + 4 (less water for each spoon of syrup) is stronger than 1 + 4 and 2 + 8.[^2] The source compares two solutions with the same dissolved mass; the card compares spoon counts.
- Concentration is the amount of dissolved substance in a given volume of solution, so doubling both syrup and water leaves the strength unchanged.[^3] This is exact only when the volumes add; syrup and water do not add perfectly, so 1 + 4 and 2 + 8 are expected to match closely, not exactly.
- Everyday example: a glass of iced tea is diluted more and more as the ice melts, the same process as thinning squash.[^4]
- Check the syrup label for allergens before tasting.[^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Dividing a paper pizza*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Equally sweet juice* and revise the trial instructions.
- **v1.0** — Introduce *Equally sweet juice* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 3.3 Molarity, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/3-3-molarity>. "Dilution is the process whereby the concentration of a solution is lessened by the addition of solvent." Fetched 2026-12-15.

[^2]: 3.3 Molarity, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/3-3-molarity>. "The solution on the right is more dilute because the copper nitrate is dissolved in more solvent." Fetched 2026-12-15.

[^3]: 3.3 Molarity, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/3-3-molarity>. "Molarity is defined as the number of moles of solute in exactly 1 liter (1 L) of the solution". Fetched 2026-12-15.

[^4]: 3.3 Molarity, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/3-3-molarity>. "For example, a glass of iced tea becomes increasingly diluted as the ice melts." Fetched 2026-12-15.

[^5]: Food allergy, NHS (National Health Service, UK). <https://www.nhs.uk/conditions/food-allergy/>. "Do check food labels and restaurant menus carefully to make sure they do not contain the food you're allergic to". Fetched 2026-12-15.
