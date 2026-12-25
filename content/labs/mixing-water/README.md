# 🌡️ Mixing lukewarm and cold water

Does mixing the same amount of each give a temperature halfway between the two starting readings? Compare 50 + 150, 100 + 100 and 150 + 50 ml in cups A, B and C, with lukewarm water listed first. Each cup holds 200 ml. Age 7–12 and 20 minutes. The child labels, pours, stirs and measures alone after an adult prepares the lukewarm water.

## 🧪 Family trial

Work on a tray at a level indoor table. Keep each water in its own bottle, marked 1 or 2 like its jug, so neither gets swapped and both keep their temperature longer. Measure both waters in the jugs before each mix and write the readings below the table. Stir five times and take a steady reading in the centre with the same thermometer. All three cups stay on the tray, so nothing needs rinsing between trials and the child can compare them side by side.

[OpenStax explains heat transfer during mixing](https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry). Approximate equal masses of water with equal volumes. If the cup and surroundings exchange little heat with the water, the equal-parts result is close to the average and the mixture with more lukewarm water should be warmer. The cup, probe and surroundings can change the reading. The amounts and temperature limit are design choices for a family trial.

## 🧑 Safety and supplies

An adult prepares the lukewarm water and measures it. Use plastic cups, water at most 35 °C and a digital probe rated for immersion that can measure chilled water. Check the probe's minimum immersion depth. A tall, narrow measuring cup helps the probe fit even in 50 ml. Use the tray and stop to wipe up any spill. Hot tap water is a scald risk for children. [Public Health Agency of Canada](https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html)

Estimated extra cost is CZK 0–10 for tap water and a little labelling tape. Reuse the tray, bottles, jugs, cups, spoon and cloth, and borrow a kitchen or school water thermometer if needed. Without one, use room-temperature and chilled water only and put the three cups in order by how cool they feel in the hand. This qualitative comparison cannot give a temperature in degrees or establish the average.

## 📐 Model

The [Blender assembly](scripts/mixing_water.py) checks the source portions and 200 ml fill for each ratio using actual mesh volumes. The three identical cups stand 8.6 cm apart, so the thermometer rests on one rim without touching the next cup. With the probe in the centre, every mixture has 2.93 cm of rim clearance and the tip is 4.47 cm under the surface and 1.75 cm above the floor. The opening shows both jugs empty and 200 ml in each cup. The tray in the model measures 43 × 20 cm. A smaller one works with the vessels in two rows.

The model represents fit. Water temperatures, probe response, physical execution, print and child trials remain pending.

## 🔬 Checked science

- Heat flows from warmer water to colder water until both have the same temperature.[^1]
- The heat the colder water gains equals the heat the warmer water loses, so equal amounts of water land about halfway.[^2] This holds when the cup and the room take little heat, and the card's figures are about, not exact.
- Hot tap water can scald a child in seconds, so the card keeps the lukewarm water at 35 °C or less.[^3] The 35 °C limit is a design choice for this card, not a figure from the source.

## 📝 Changelog

- **v3.1** — Clarify steps 2, 3 and 4. Correct the English wording of the supplies.
- **v3.0** — Add a simpler start and a link to *Heat stores*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Lukewarm and cold mix* and revise the trial instructions.
- **v1.2** — Rename the title, add checked-science sources and explain the heat transfer reason.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mixing lukewarm and cold water* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "energy is transferred from the hotter to the colder object until the bodies reach thermal equilibrium". Fetched 2026-12-15.

[^2]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "the heat gained by the colder object must equal the heat lost by the hotter object, due to conservation of energy". Fetched 2026-12-15.

[^3]: Water temperature and scalds, Public Health Agency of Canada. <https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html>. "hot tap water can burn a young child in seconds". Fetched 2026-12-15 (WebFetch only).
