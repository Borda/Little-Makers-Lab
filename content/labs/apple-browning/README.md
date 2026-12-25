# 🍎 Apple browning

How much will each half of a fresh apple slice brown in 15 minutes? This kitchen card compares a dry half with one coated in lemon juice. The child follows one pair through time. The three observations are repeated readings of that pair.

## 🧪 Family trial

Use one freshly cut, untreated slice from snack preparation, a teaspoon of lemon juice already on hand and one cotton bud. Allow about 20 minutes, including setup. The estimated share of food used is under CZK 20. Borrow the kitchen tools and use a clock if needed. No purchases or prices have been verified.

1. Work at a clean kitchen table under steady light. Wash hands together and rinse the apple under running water before slicing. Only the adult cuts the slice in half and puts the knife away. Skip the activity if either fruit is unsuitable for the family. The child slides the halves two fingers apart.
2. Ask the child to predict which half will brown more, allowing a tie. The adult puts the teaspoon of juice in a bowl. The child dips a cotton bud in it and presses it on one half, three times in all, then spreads the juice over the whole top until it shines. The other half stays dry. The bud then lies beside the wet half to mark it. The child applies the juice with a bud because three single drops from a teaspoon are hard for small hands to control. Restart with a fresh slice if juice reaches the dry half. Keep juice away from eyes.
3. Start timing immediately. At 0, 5 and 15 minutes the child matches each half to the four printed shades and draws the same mark: a ring for pale, one to three dots for browner. Ignore the shine of the juice and the dark pips. The adult only calls the times. The shades are an ordinal aid for this comparison, not a measurement. An unchanged pair is a valid observation. The picture guide then suggests another look at 30 minutes.
4. Stop after the last reading. Discard the test pieces without tasting, wash hands and clean the tools and board. For the challenges an adult cuts a fresh slice. A child can write a letter in juice on it, or treat one half with water and the other with juice.

Ages 4–12 stay because the cut is the only adult action in the steps. An adult reads the text aloud to a child who cannot read yet.

## 📐 Model

The [model](scripts/apple_browning.py) shows the instant before spreading the three dabs of juice. The [dimensions](dimensions.yaml) describe an example rather than a required fruit size. The Blender mesh check measured two 3.5 × 7 × 1 cm half slices, a 2.5 cm gap and contact with the 15 × 9.5 cm board. All three illustrated drops touched the right half inside its peel. Their gold tint helps locate them. The static scene cannot verify spreading, colour change, timing or usability. Physical and child trials are pending.

## 💡 Sources

- The Institute of Food Science and Technology explains [how oxygen and acidity affect browning](https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning). Its experiment compares untreated fruit with pieces placed in water, sugar solution or lemon juice. This card uses a single divided slice and an adult-only cut. Three dabs, the four shades and the observation schedule are design choices. Comparing lemon juice with a dry surface cannot isolate the effect of acidity alone.
- The CDC's [food safety guidance](https://www.cdc.gov/food-safety/prevention/) covers washing hands, rinsing fruit and cleaning kitchen equipment.

## 🔬 Checked science

- A cut apple browns because oxygen from the air reaches the cut flesh.[^1] The source names an enzyme and phenols behind the colour; the card says only that substances in the apple join with oxygen.
- The acid in lemon juice can slow the browning.[^2] The source says an acid can stop the enzymes working properly, so the card says "can slow".
- Water with sugar, as in jam, keeps air away from the enzymes and prevents browning.[^3] A coat of juice may also act as a barrier to air, so the lemon-against-dry comparison cannot show that acidity alone is the cause. The water challenge for ages 10–12 explores this. The card asks its result as a question.
- Wash hands with soap and warm water for 20 seconds before and after preparing fresh produce.[^4]
- Rinse produce under plain running water, rubbing gently.[^5]

## 📝 Changelog

- **v3.1** — Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Milk curds*. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Apple browning* and revise the trial instructions.
- **v1.1** — Cite IFST for the comparison of treated and untreated fruit.
- **v1.1** — Clarify the browning cause, add checked-science sources and reword the colour-check step.
- **v1.0** — Introduce *Apple browning* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Oxygen in the air can cause sliced fruit to brown, a process called enzymic browning (an oxidation reaction)." Fetched 2026-12-15.

[^2]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Lemon juice contains an acid which can stop enzymes working properly as enzymes often work best at a certain pH." Fetched 2026-12-15.

[^3]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Water and sugar, in jam for example, stops oxygen in the air getting to the enzymes and prevents the browning." Fetched 2026-12-15.

[^4]: Preventing Food Poisoning, Centers for Disease Control and Prevention. <https://www.cdc.gov/food-safety/prevention/>. "Wash for at least 20 seconds with soap and warm or cold water." Fetched 2026-12-20.

[^5]: Developing Confidence in the Kitchen, Figure 1.4, University of Maryland Extension. <https://extension.umd.edu/resource/developing-confidence-kitchen-how-adults-and-older-siblings-can-assist-youth-2-years-and-washing>. "rub with your hands under running tap water." Fetched 2026-12-20.
