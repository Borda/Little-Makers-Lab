# 🧪 Fizzy tablet race

Ages 7–12, about 20 minutes. Does half an effervescent tablet vanish sooner in lukewarm water than in cold water? The child drops two matching halves into two identical cups at the same moment and reads one stopwatch for both. The question is about speed, with temperature as the only change. The nearest labs are [dissolving sugar](../dissolving-sugar/README.md), which changes the size of the pieces at one temperature and is the next lab on the trail, and [bubbles on a raisin](../raisin-bubbles/README.md), which looks at where dissolved gas first appears. [Mixing lukewarm and cold water](../mixing-water/README.md) measures temperature, not speed.

The child tapes, measures, snaps, drops, times and writes. The adult brings two jugs of water, helps with pouring and keeps the tube of tablets. The second page shows how to tape the cold cup and pour to 5 cm beside a standing ruler, snap a tablet evenly, let both halves go together and read two times from one stopwatch. It also covers uneven halves and a floating piece.

## 🧪 Family trial

Use a table indoors on a tray. Provide five effervescent vitamin C tablets from one tube, two identical clear cups at least 9 cm tall, two jugs, a 3 cm strip of tape, a ruler, a pencil, a stopwatch, cold water and lukewarm water at most 35 °C. Three tablets make three rounds. The fourth replaces a badly snapped one and the fifth serves the challenge for ages 10–12.

1. The child sticks the 3 cm tape lengthways, high on one dry cup, above the coming water, so that it never hides the tablet. With an adult they pour cold water into the taped cup and lukewarm water into the other, 5 cm from the bottom in both. The child holds the ruler and calls stop while the adult pours.
2. The child snaps one tablet in two with dry hands, lays one half on the other to compare them and points to a favourite.
3. The child holds one half just above each cup, drops both together and starts the stopwatch at once. The short delay is the same for both cups, so the comparison stays fair. Nobody stirs.
4. The child looks from above, notes the time when the last piece of tablet is gone in one cup and lets the stopwatch run for the other. Bubbles alone no longer count. If a piece is left after 5 minutes, stop and write "5+".
5. Rinse the cups, pour fresh water from freshly filled jugs and repeat with a new tablet. Three rounds fill the table.

The challenge for ages 10–12 mixes equal amounts of cold and lukewarm water and asks for a new guess and a timed half tablet. A younger helper can watch one cup.

**Why it fizzes.** An effervescent tablet holds an acid and a carbonate. Once water dissolves them they react and release carbon dioxide, which forms the bubbles. In warmer water the particles move faster and hit harder, so the tablet breaks up sooner. The drawing beside the explanation shows this with short and long arrows. It is a schematic: real particles move in every direction and are far too small to see. The card does not state how many seconds each cup takes. No trial times are recorded yet.

**Safety.** Water at the table: strongly recommend adult help. An adult fills the jug of lukewarm water from the tap and keeps it at most 35 °C, as in the [mixing water](../mixing-water/README.md) lab, which cites the Public Health Agency of Canada on scalds from hot water. No kettle water at the child's reach. Tablets look like sweets, so the adult keeps the tube and hands out one tablet at a time. Nobody drinks or tastes the water or the tablet, and the water is poured away afterwards. Cups stay open, never lidded or capped, because the gas would build pressure. Check the leaflet of the tablets in use for allergens and for any age limit. Stop when foam overflows, water spills or a tablet ends up in a mouth. Wipe spilled water at once.

**Estimated budget.** About CZK 30–100 for one tube of effervescent vitamin C tablets. Borrow the cups, jugs, tray, ruler, tape, pencil and stopwatch. These are planning estimates with no purchases or price survey.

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
| Yellow tape strip on the cold cup, design value from its bottom (cm) | 6.9 to 8.6, 2.9 wide      |

The tablet is modelled as a flat disc 2.4 cm across and 0.55 cm thick. These sizes are estimates. Tablets differ, so measure the tablet in use before relying on the clearance. The 3 cm free space was set as a design margin for foam. Real foam height is not measured.

The checks establish static fit only: equal water, a half tablet that lies flat on the cup floor and is covered by water, headroom to the rim, tape above the water and every part inside the tray. Dissolving time, foam height, the effect of temperature and completion by a child need a physical trial. No timing or family results are recorded.

## 🔬 Checked science

- An acid and baking soda (sodium bicarbonate) react and make bubbles of carbon dioxide gas.[^1] One effervescent vitamin C formulation lists both sodium hydrogen carbonate and citric acid.[^4] Check the tube for these ingredients before using this explanation. Formulations vary.
- A higher temperature gives a larger share of particles with enough energy to react, so the reaction runs faster.[^2][^3] Dissolving of the tablet also matters in the real cup, so the model explains the trend and gives no number of seconds.
- Cold slows the reactions that spoil food, so food keeps longer in a refrigerator.[^5] This is the everyday example on the card.
- The old card example, sugar dissolving sooner in warm tea, was `unable to verify` and was removed from the card.

## 📝 Changelog

- **v3.1** — Draw level water in the tilted jug.
- **v3.0** — Add a simpler start and a link to *Dissolving sugar*. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Fizzy tablet race* and revise the trial instructions.
- **v1.1** — Add a tablet symbol and document ingredients in a verified formulation.
- **v1.0** — Introduce *Fizzy tablet race* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 4.2 Classifying Chemical Reactions, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions>. "When it reacts with an acid such as lemon juice, buttermilk, or sour cream in a batter, bubbles of carbon dioxide gas are formed" Fetched 2026-12-23.

[^4]: Redoxon Double Action 1000 mg/10 mg Effervescent Tablets, Summary of Product Characteristics, §§2 and 6.1, Health Products Regulatory Authority, Ireland. <https://assets.hpra.ie/products/Human/13397/Licence_PA1410-050-001_10112022095741.pdf#page=6>. "Sodium hydrogen carbonate Anhydrous sodium carbonate Anhydrous citric acid" Fetched 2026-12-16.

[^2]: 12.5 Collision Theory, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory>. "A higher temperature represents a correspondingly greater fraction of molecules possessing sufficient energy" Fetched 2026-12-23.

[^3]: 12.5 Collision Theory, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory>. "the temperature of matter is a measure of the average kinetic energy of its constituent atoms or molecules" Fetched 2026-12-23.

[^5]: 12.2 Factors Affecting Reaction Rates, Chemistry 2e, OpenStax (Rice University). <https://openstax.org/books/chemistry-2e/pages/12-2-factors-affecting-reaction-rates>. "the lower temperature inside of a refrigerator slows that process so that the same food remains fresh for days" Fetched 2026-12-23.
