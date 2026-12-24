# 🍋 Milk curds

Ages 7–12, about 20 minutes plus a few minutes of adult preparation. The child gives three equal cups of milk the same two teaspoons of liquid: water only, half water and half lemon juice, or juice only. Then a sieve shows which cups made curds.

## 🧪 Family trial

An adult strains the juice of one lemon and makes one batch of the same whole milk lukewarm, never hot. The child works at a stable indoor table and does everything else.

1. Mark three matching clear cups A, B and C with a marker. Pour 60 ml of milk into each. Four 15 ml tablespoons replace a measuring jug.
2. Spoon in the water first: two 5 ml teaspoons into A and one into B. Then the juice: one into B and two into C. Water before juice keeps the spoon from carrying juice into A. Every cup receives 10 ml. Rinse the spoon.
3. Stir A, B and C five times each, in this order. Start the timer and stop it after 2 minutes.
4. Lay a fine sieve on the bowl. Pour in all of A and draw a mark: a ring for no curds, one dot for a few, three dots for many. Rinse the sieve under water before B and again before C, so that curds from one cup are not counted for the next.

The table, the order and the marks are the same in each round, so only the share of juice differs. C waits slightly longer than A because one sieve serves three cups. The marks are an ordinal aid, not a measurement. An empty sieve is a valid result. When it stays empty every time, prepare new samples and lay a clean, tightly woven cloth in the sieve. Curds from A suggest juice on the spoon, the cup or the sieve. Dose and waiting time are design choices to check in the kitchen.

A younger child can watch the sieve and call out the first curd. Ages 7–9 order the cups by their curds. Ages 10–12 mix their own two teaspoons and look for the smallest share of juice that still makes curds.

**Safety.** Skip this activity for milk or citrus allergy. Dairy-free drinks need their own experiment because the proteins differ. Keep hot equipment under adult control and use only lukewarm milk on the table. Nobody tastes the samples. Wipe up spills and pour the samples away at the end. [Milk allergy guidance](https://www.foodallergy.org/living-food-allergy/food-allergy-essentials/common-allergens/milk).

**Estimated budget.** CZK 10–25 for the milk and one lemon. The challenge for ages 10–12 needs another 60 ml of milk and one washed cup. Reuse cups, a bowl and a kitchen sieve. This is a planning estimate with no price survey.

## 💡 Evidence

Acid makes casein, a milk protein, gather into clumps that can be strained. A plain-water comparison helps distinguish the effect of lemon juice from stirring and diluting the milk. [Mississippi State University casein activity and chemistry](https://4h.extension.msstate.edu/resources/publications/experiments-food-science-laboratory-manual) and [Scientific American comparison including lemon juice](https://www.scientificamerican.com/article/a-milk-curdling-activity/).

## 📐 Geometry

The [model](scripts/curd_flakes.py) reads [centimetres](dimensions.yaml) and shows the moment before the first teaspoon, so the opening does not reveal a result. The sizes are design estimates for a kitchen sieve, a bowl and drinking cups. Running `make model curd-flakes` measured:

| Check                                    | Result                                |
| ---------------------------------------- | ------------------------------------- |
| Sieve and bowl                           | 12.80 cm across, rim rests on the lip |
| All three samples in the bowl            | 210 ml, 1.86 cm below the wire basket |
| Room in each cup after both teaspoons    | 5.04 cm to the rim                    |
| Gap from sieve to cup A and between cups | 1.60 cm and 1.40 cm                   |

The model checks static fit only. Curd formation, the dose and trials with children remain pending.

## 🔬 Checked science

- An acid makes the milk protein casein come out of the milk as curds.[^1][^2] The source uses vinegar, so lemon juice as the acid is a close case.
- Cottage cheese is made from this acid casein.[^3]
- Cow milk allergy is the most common food allergy in infants and young children.[^4] This source is a food allergy charity, not on the usual list, so it supports only the reason for the skip-if-sensitive line.
- The old card sentence that sour milk curdles the same way was `unable to verify` and was replaced by the cottage cheese example.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Butter from cream*. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Milk curds* and revise the trial instructions.
- **v1.1** — Add checked-science sources and the cottage cheese example to the reason.
- **v1.0** — Introduce *Milk curds* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Experiments in Food Science Laboratory Manual, Mississippi State University Extension, Center for 4-H Youth Development. <https://4h.extension.msstate.edu/resources/publications/experiments-food-science-laboratory-manual>. "the precipitation of protein (casein) from milk with an acid (vinegar)" Fetched 2026-12-15.

[^2]: Experiments in Food Science Laboratory Manual, Mississippi State University Extension, Center for 4-H Youth Development. <https://4h.extension.msstate.edu/resources/publications/experiments-food-science-laboratory-manual>. "When casein loses its negative charge, it precipitates as curds." Fetched 2026-12-15.

[^3]: Experiments in Food Science Laboratory Manual, Mississippi State University Extension, Center for 4-H Youth Development. <https://4h.extension.msstate.edu/resources/publications/experiments-food-science-laboratory-manual>. "This acid casein is the basis for the manufacture of cottage cheese and cream cheese." Fetched 2026-12-15.

[^4]: Milk, Food Allergy Research & Education (FARE). <https://www.foodallergy.org/living-food-allergy/food-allergy-essentials/common-allergens/milk>. "Cow’s milk allergy is the most common food allergy in infants and young children." Fetched 2026-12-15.
