# 🍎 Apple browning

How much will each half of a fresh apple slice brown in 15 minutes? This kitchen card compares a dry half with one coated in lemon juice. The child follows one pair through time. The three observations are repeated readings of that pair.

## 🧪 Family trial

Use one freshly cut, untreated slice from snack preparation and a little lemon juice already on hand. Allow about 20 minutes, including setup. The estimated share of food used is under CZK 20. Borrow the kitchen tools and use a clock if needed. No purchases or prices have been verified.

1. Work at a clean kitchen table under steady light. Wash hands together and rinse the apple under running water before slicing. Only the adult cuts the slice in half and puts the knife away. Keep juice away from eyes. Skip the activity if either fruit is unsuitable for the family.
2. Ask the child to predict which side will brown more, allowing a tie. Space the halves apart, keep the left dry and spread three drops over the top of the right half. Restart with a fresh slice if juice reaches the left.
3. Start timing immediately. Record both flesh colours at 0, 5 and 15 minutes from that start. A younger child can point and dictate while an adult keeps time and writes. Compare changes from each starting colour, ignoring the shine of the juice and the dark pips. An unchanged pair is a valid observation.
4. Stop after the last reading. Discard the test pieces without tasting, wash hands and clean the tools and board. For a second comparison try one drop on a fresh matching slice of the same apple, keeping the other conditions fixed.

## 📐 Model

The [model](scripts/apple_browning.py) shows the instant before spreading the juice. The [dimensions](dimensions.yaml) describe an example rather than a required fruit size. The Blender mesh check measured two 3.5 × 7 × 1 cm half slices, a 2.5 cm gap and contact with the 15 × 9.5 cm board. All three illustrated drops touched the right half inside its peel. Their gold tint helps locate them. The static scene cannot verify spreading, colour change, timing or usability. Physical and child trials are pending.

## 💡 Sources

- The American Chemical Society explains the role of oxygen and acidity in [A is for Apple](https://www.acs.org/education/whatischemistry/adventures-in-chemistry/science-abc/apples-with-appeal.html). Its [Slowing Apple Browning](https://www.acs.org/education/celebrating-chemistry-editions/2021-ncw/slowing-apple-browning.html) compares treatments against an untreated slice. This card uses a single divided slice and an adult-only cut. Three drops and the observation schedule are design choices. Comparing lemon juice with a dry surface cannot isolate the effect of acidity alone.
- The FDA covers [washing hands and rinsing fruit](https://www.fda.gov/consumers/consumer-updates/7-tips-cleaning-fruits-vegetables) and [clean kitchen equipment](https://www.fda.gov/food/buy-store-serve-safe-food/selecting-and-serving-produce-safely).

## 🔬 Checked science

- A cut apple browns because oxygen from the air reaches the cut flesh.[^1] The source names an enzyme and phenols behind the colour; the card says only that substances in the apple join with oxygen.
- The acid in lemon juice can slow the browning.[^2] The source says an acid can stop the enzymes working properly, so the card says "can slow".
- Water with sugar, as in jam, keeps air away from the enzymes and prevents browning.[^3] A coat of juice may also act as a barrier to air, so the lemon-against-dry comparison cannot show that acidity alone is the cause.
- Wash hands with soap and warm water for 20 seconds before and after preparing fresh produce.[^4]
- Rinse produce under plain running water, rubbing gently.[^5]

## 📝 Changelog

- **v1.1** — Clarify the browning cause, add checked-science sources and reword the colour-check step.
- **v1.0** — Introduce *Apple browning* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Oxygen in the air can cause sliced fruit to brown, a process called enzymic browning (an oxidation reaction)." Fetched 2026-12-15.

[^2]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Lemon juice contains an acid which can stop enzymes working properly as enzymes often work best at a certain pH." Fetched 2026-12-15.

[^3]: Fruit and vegetables: enzymic browning, Institute of Food Science and Technology. <https://www.ifst.org/lovefoodlovescience/resources/fruit-and-vegetables-enzymic-browning>. "Water and sugar, in jam for example, stops oxygen in the air getting to the enzymes and prevents the browning." Fetched 2026-12-15.

[^4]: 7 Tips for Cleaning Fruits, Vegetables, U.S. Food and Drug Administration. <https://www.fda.gov/consumers/consumer-updates/7-tips-cleaning-fruits-vegetables>. "Wash your hands for 20 seconds with warm water and soap before and after preparing fresh produce" Fetched 2026-12-15.

[^5]: 7 Tips for Cleaning Fruits, Vegetables, U.S. Food and Drug Administration. <https://www.fda.gov/consumers/consumer-updates/7-tips-cleaning-fruits-vegetables>. "Gently rub produce while holding under plain running water" Fetched 2026-12-15.
