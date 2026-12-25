# 🎡 Wheel of fortune

Which sector gets more hits in 20 spins? Unlike the neighbouring colour draw, the choices here differ by how much of a turn they cover. Allow about 30–55 minutes for ages 7–12. The child builds and spins alone. An adult stays close while the push pin is in use and puts the small parts away.

The finished toy is a card wheel glued to a box lid. A paper clip holds a card arrow and turns on a push pin, which stands in a ball of clay hidden under the lid. The bare version on the table, with a pencil tip as the axle, is the simpler start.

## 🧪 Family trial

Use a flat indoor table. Lay cereal box card with its printed side down, trace a mug with an approximately 10 cm rim, mark the midpoint of the widest span and use the corner of a 6 × 6 cm paper scrap to make a right angle there. A triangle marks the narrow sector and a circle the wide one, so the signs still work without colour. Colour the narrow sector yellow and the wide one blue. Cut out the wheel and glue its whole printed side to the middle of the lid.

Leave the lid standing on its rim while the pin goes through the dot. The rim is higher than the pin is long, so the point stays away from the table. Take the pin out, turn the lid over and press the clay on the hole. Slide the arrow between the two loops of the clip. Turn the lid back and push the pin through the empty loop into the clay. The gap under its head lets the clip move. Check that a flick carries the arrow at least once round.

Guess how many of 20 spins will stop in the narrow sector. Hold the lid by its edge and flick the arrow from the side. Play three games of 20 counted spins with the same wheel and pointer, and tally on the scrap. Read the sector under the tip. Repeat any result on a border and do not count a try when the clip rubs. The two totals of a game add up to 20. Compare the counts with the guess and with each other. An ideal uniform spinner gives the wide sector three times the chance of the narrow sector. A small sample may vary, and the hand-made spinner may favour some directions. For the oldest group, pin a paper wheel with two equal halves on top and compare another set of 20 spins.

The wheel lies flat on purpose. On an upright wheel gravity would pull a heavier side down and change the chances.

## 📐 Geometry

The [model](scripts/fortune_wheel.py) checks the 10 cm wheel with 90° and 270° sectors on a 14 × 14 × 3 cm lid, which leaves a 2 cm border for the holding hand. The wheel and the 4 × 1 cm arrow both fit on a 15 × 12 cm piece of card. The arrow tip turns 4.6 cm from the pin and stays 0.4 cm inside the rim. The card rides 0.09 cm above the wheel on the lower loop of the clip. With a 0.3 cm gap between wheel and pin head, the clip has 0.07 cm of free height and 0.17 cm of play around the shaft. The 1 cm head covers the clip end by 0.18 cm, so the clip cannot lift off. The pin enters the 1.5 cm high clay by 0.5 cm and ends 1.0 cm inside it. The clay hangs 1.35 cm above the table.

The static check covers placement. Spin consistency, the hold of the clay, timing, physical printing and trials with children are pending.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a cereal box, a used box lid, a paper offcut, a household clip and pin, a little clay from an opened pack, glue stick, scissors, ruler, pencil, two coloured pencils and mug. No purchases or current prices were recorded.

- [NZCER Assessment Resource Banks, Making spinners](https://arbs.nzcer.org.nz/resources/making-spinners) demonstrates a clip on a pencil pivot and tallying the outcomes. The simpler start keeps that pivot. The card uses an intact clip and two sectors with an easy-to-draw right angle.
- [City College of New York, Probability Theory I, Example 11C](https://math.sci.ccny.cuny.edu/document/2026-20900-04-chapter10.pdf#page=185) explains how unequal sectors change the likelihood of results.
- [American Academy of Pediatrics, Choking prevention](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx) recommends keeping small household objects out of reach of infants and young children. Put the pin, clip and clay away after play.

## 🔬 Checked science

- Sectors of different size are not equally likely, because the chance depends on the physical size of each sector.[^1] The source says only that unequal sectors give unequal chances; the 3 : 1 ratio for the 270° and 90° sectors is the card's ideal-spinner arithmetic.
- Over many spins the share of results approaches the expected probability, but a short run, such as 20 spins, can differ from it.[^2]
- Young children can choke on small objects such as the clip, so put it away after play.[^3]

## 📝 Changelog

- **v4.0** — Rebuild *Wheel of fortune* as a game on a box lid. Glue a card wheel to the lid and let a paper clip with a card arrow turn on a push pin held in clay. Keep the wheel on the table with a pencil tip as the simpler start. Test the two equal halves on a paper wheel pinned on top. Redraw the illustrations in 8 steps, replace both troubleshooting tips and set the time to 30–55 minutes.
- **v3.0** — Add a simpler start and a link to *Adding the scores of two dice*. Set the suggested age to 7–12 instead of 6–12. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Wheel of fortune* and revise the trial instructions.
- **v1.1** — Add checked-science sources, including a choking warning for the clip.
- **v1.0** — Introduce *Wheel of fortune* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Probability Theory I, Chapter 10, Example 11C, City College of New York. <https://math.sci.ccny.cuny.edu/document/2026-20900-04-chapter10.pdf>. "are not equally likely unless the sectors have equal area." Fetched 2026-12-15.

[^2]: 3.1 Terminology, Introductory Statistics 2e, OpenStax (Rice University). <https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology>. "The long-term relative frequency of obtaining this result would approach the theoretical probability" Fetched 2026-12-15.

[^3]: Choking Prevention for Babies & Children, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Young children can choke easily on food or small objects that they can reach." Fetched 2026-12-15.
