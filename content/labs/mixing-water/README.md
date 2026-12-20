# 🌡️ Mixing lukewarm and cold water

Does mixing the same amount of each give a temperature halfway between the two starting readings? Compare 50 + 150, 100 + 100 and 150 + 50 mL, with lukewarm water listed first. Each trial makes 200 mL. Estimated age 7–12 and 20 minutes, with help preparing and handling the water.

## 🧪 Family trial

Work on a tray at a level indoor table. Keep the two source temperatures as close to their initial readings as possible and check both before each trial. Stir each mixture before taking a steady reading with the same thermometer in the centre. Rinse the mixing cup with room-temperature water and dry it between trials. Use the same cup and thermometer, and measure each mixture promptly after stirring.

[OpenStax explains heat transfer during mixing](https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry). Approximate equal masses of water with equal volumes. If the cup and surroundings exchange little heat with the water, the equal-parts result is close to the average and the mixture with more lukewarm water should be warmer. The cup, probe and surroundings can change the reading. The amounts and temperature limit are design choices for a family trial.

## 🧑 Safety and supplies

An adult prepares the water and helps with pouring and the thermometer. Use plastic cups, water at most 35 °C and a digital probe rated for immersion that can measure chilled water. Check the probe's minimum immersion depth. A tall, narrow measuring cup helps the probe fit even in 50 mL. Use the tray and stop to wipe up any spill. Hot tap water is a scald risk for children. [Public Health Agency of Canada](https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html)

Estimated extra cost is CZK 0–10 for tap water and a little labelling tape. Reuse the tray, cups and spoon, and borrow a kitchen or school water thermometer if needed. Without one, use room-temperature and chilled water only. Describe how cool the outside of the same thin plastic cup feels after each mix. This qualitative comparison cannot give a temperature in degrees or establish the average.

## 📐 Model

The [Blender assembly](scripts/mixing_water.py) checks the source portions and 200 mL fill for each ratio using actual mesh volumes. With the probe in the centre of the modelled cup, every mixture has 2.93 cm of rim clearance and the tip is 4.47 cm under the surface and 1.75 cm above the floor. The opening shows the equal-parts trial after pouring. The source cups are empty and the mixing cup contains the measured volume.

The model represents fit. Water temperatures, probe response, physical execution, print and child trials remain pending.

## 🔬 Checked science

- Heat flows from warmer water to colder water until both have the same temperature.[^1]
- The heat the colder water gains equals the heat the warmer water loses, so equal amounts of water land about halfway.[^2] This holds when the cup and the room take little heat, and the card's figures are about, not exact.
- Hot tap water can scald a child in seconds, so the card keeps the lukewarm water at 35 °C or less.[^3] The 35 °C limit is a design choice for this card, not a figure from the source.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Lukewarm and cold mix* and revise the trial instructions.
- **v1.2** — Rename the title, add checked-science sources and explain the heat transfer reason.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Mixing lukewarm and cold water* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "energy is transferred from the hotter to the colder object until the bodies reach thermal equilibrium". Fetched 2026-12-15.

[^2]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "the heat gained by the colder object must equal the heat lost by the hotter object, due to conservation of energy". Fetched 2026-12-15.

[^3]: Water temperature and scalds, Public Health Agency of Canada. <https://www.canada.ca/en/public-health/services/water-temperature-burns-scalds.html>. "hot tap water can burn a young child in seconds". Fetched 2026-12-15 (WebFetch only).
