# 🧪 Fizzy tablet race

Ages 7–12 with an adult, about 20 minutes. Does half an effervescent tablet vanish sooner in lukewarm water than in cold water? The child drops two matching halves into two identical cups at the same moment and reads one stopwatch for both. The question is about speed, with temperature as the only change. The nearest labs are [dissolving sugar](../dissolving-sugar/README.md), which changes the size of the pieces at one temperature, and [bubbles on a raisin](../raisin-bubbles/README.md), which looks at where dissolved gas first appears. [Mixing lukewarm and cold water](../mixing-water/README.md) measures temperature, not speed. This lab replaces the first-bubble observation of the former soda and vinegar bowl with a timed comparison. The soda and vinegar idea returns in the third challenge for a child with no tablet: half a teaspoon of soda in each cup, then equal cold and lukewarm vinegar, with a guess and a timed fizz. The challenge text itself names the baking soda and vinegar, which stay out of the supply list because the card is full.

## 🧪 Family trial

Use a table indoors on a tray. Provide three effervescent vitamin C tablets from one tube, two identical clear cups at least 9 cm tall, one strip of tape, a ruler, a stopwatch, cold water and lukewarm water at most 35 °C.

1. An adult pours cold water into one cup and lukewarm water into the other, and measures 5 cm from the bottom with the ruler. The cold cup gets the tape.
2. An adult snaps one tablet in two. The child holds the halves together and checks that they match, then takes one in each hand.
3. An adult starts the stopwatch. The child drops both halves in at the same time and does not stir.
4. The child notes the time when the last piece of tablet is gone in each cup and lets the stopwatch run. If a cup is still fizzing after 5 minutes, stop and write "5+".
5. Rinse the cups, pour fresh water and repeat with a new tablet. Three pairs fill the table. A repeated cold or lukewarm run shows how much two runs of the same setting differ.

**Why it fizzes.** An effervescent tablet holds an acid and a carbonate. Once water dissolves them they react and release carbon dioxide, which forms the bubbles. In warmer water the particles move faster and meet the tablet more often and harder, so it breaks up sooner. The card states this cause and leaves the result open. It is an adaptation of the standard effect of temperature on reaction rate, as taught in Brown, LeMay and Bursten, _Chemistry: The Central Science_ (the chapter on chemical kinetics). The card does not state how many seconds each cup takes. No trial times are recorded yet.

**Safety.** Water at the table: strongly recommend adult help. An adult prepares the lukewarm water from the tap and keeps it at most 35 °C, as in the [mixing water](../mixing-water/README.md) lab, which cites the Public Health Agency of Canada on scalds from hot water. No kettle water at the child's reach. Tablets look like sweets, so the adult keeps the tube and hands out one tablet at a time. Nobody drinks or tastes the water or the tablet, and the water is poured away afterwards. Cups stay open, never lidded or capped, because the gas would build pressure. Check the leaflet of the tablets in use for allergens and for any age limit. Wipe spilled water at once.

**Estimated budget.** About CZK 30–100 for one tube of effervescent vitamin C tablets. Borrow the cups, tray, ruler, tape and stopwatch. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/fizzy_tablet.py) reads [centimetres](dimensions.yaml). Running `make model fizzy-tablet` measured two identical tapered cups, 9.5 cm tall, with a 5 cm floor and a 7 cm mouth, standing on a tray with the 20 cm ruler, a stopwatch and the two tablet halves.

| Measurement                                                          | Value                     |
| -------------------------------------------------------------------- | ------------------------- |
| Water surface above the table (cm)                                   | 5 in both cups            |
| Water depth over the cup floor (cm)                                  | 4.75                      |
| Water in each cup (ml)                                               | 113.7, equal in both cups |
| Free space from water to rim (cm)                                    | 4.5                       |
| Water above a lying half tablet (cm)                                 | 4.20                      |
| Half tablet footprint on the cup floor (cm)                          | 2.40 × 1.20               |
| Half tablet volume (cm³)                                             | 1.241, equal for both     |
| Yellow tape strip on the cold cup, design value from its bottom (cm) | 1.2 to 8.2, 1.6 wide      |

The tablet is modelled as a flat disc 2.4 cm across and 0.55 cm thick. These sizes are estimates. Tablets differ, so measure the tablet in use before relying on the clearance. The 3 cm free space was set as a design margin for foam. Real foam height is not measured.

The checks establish static fit only: equal water, a half tablet that lies flat on the cup floor and is covered by water, headroom to the rim and every part inside the tray. Dissolving time, foam height, the effect of temperature and completion by a child need a physical trial. No timing or family results are recorded.

## 🔬 Checked science

- An acid and baking soda (sodium bicarbonate) react and make bubbles of carbon dioxide gas.[^1] One effervescent vitamin C formulation lists both sodium hydrogen carbonate and citric acid.[^4] Check the tube for these ingredients before using this explanation. Formulations vary.
- A higher temperature gives a larger share of particles with enough energy to react, so the reaction runs faster.[^2][^3] Dissolving of the tablet also matters in the real cup, so the model explains the trend and gives no number of seconds.
- The old card example, sugar dissolving sooner in warm tea, was `unable to verify` and was removed from the card.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Fizzy tablet race* and revise the trial instructions.
- **v1.1** — Add a tablet symbol and document ingredients in a verified formulation.
- **v1.0** — Introduce *Fizzy tablet race* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 4.2 Classifying Chemical Reactions, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions>. "When it reacts with an acid such as lemon juice, buttermilk, or sour cream in a batter, bubbles of carbon dioxide gas are formed" Fetched 2026-12-15.

[^4]: Redoxon Double Action 1000 mg/10 mg Effervescent Tablets, Summary of Product Characteristics, §§2 and 6.1, Health Products Regulatory Authority, Ireland. <https://assets.hpra.ie/products/Human/13397/Licence_PA1410-050-001_10112022095741.pdf#page=6>. "Sodium hydrogen carbonate Anhydrous sodium carbonate Anhydrous citric acid" Fetched 2026-12-16.

[^2]: 12.5 Collision Theory, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory>. "A higher temperature represents a correspondingly greater fraction of molecules possessing sufficient energy" Fetched 2026-12-15.

[^3]: 12.5 Collision Theory, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory>. "the temperature of matter is a measure of the average kinetic energy of its constituent atoms or molecules" Fetched 2026-12-15.
