# 💧 Evaporative cooling

Which sensor cools more while both receive the same airflow? One probe is wrapped in damp cotton and its match in dry cotton. The child predicts a winner, fans both probes and compares the two readings. The [Met Office wet-bulb explanation](https://www.metoffice.gov.uk/blog/2025/what-wet-bulb-temperatures-are-and-what-they-are-used-for) describes the cooling and the [US National Weather Service](https://www.weather.gov/source/zhu/ZHU_Training_Page/definitions/dry_wet_bulb_definition/dry_wet_bulb.html) explains why humidity affects the difference.

## 🧪 Family trial

Use a dry, level table away from direct sun, radiators and strong draughts. Use matching water-resistant probes with blunt tips that display room temperature continuously. Lay each thermometer on its own block so the whole 6 cm probe projects freely. The blocks stand 4 cm apart. Cut two equal 3 × 10 cm strips from the same scrap, which controls for the cloth itself. Leave a bowl of water in the room for an hour so the water does not start colder or warmer than the air. Wring out the damp strip so water stays away from the displays, wind both strips to the end and hold each with a small elastic band. Start with matching bare readings. Hold a 20 × 10 cm card upright 10 cm in front of both probes and wave it for two minutes. Record both values. Take off the strips, dry the probes, wait for matching readings and repeat once with the damp strip on the other probe. Row 3 of the table belongs to the older child’s challenge, the same two minutes without waving. The swap shows whether the difference follows the water or the thermometer. If the bare readings never match, compare how far each one drops. A tie is a valid result, especially in humid air or with whole-degree thermometers.

An adult cuts the strips and the card, chooses blunt probes and helps tape them down. The child does the rest. Stop and dry any spilled water. Follow the [family water guidance](../../guide/langs/en.md). Use borrowed kitchen probes and reused blocks, cloth and cardboard. Tape, elastic bands and water cost an estimated CZK 0–10 if already available. If no pair of suitable probes is available, a child can first wrap one finger in a damp strip and another in a dry one and blow on both. That observation gives no temperature readings.

## 📐 Model

The [geometry check](scripts/evaporative_cooling.py) measured two matching 6 cm probes with 3 cm cloth wraps and 3.1 cm clearance to the support blocks. Both cuffs hang 2.42 cm above the table. The scene uses [representative dimensions](dimensions.yaml) and shows the card lying ready beside the thermometers before use. Airflow, temperature drop, timing and household probe behaviour have yet to be verified in a physical or family trial.

## 🔬 Checked science

- Evaporating water draws heat from the thermometer it wets, so the reading drops.[^1] The source describes a wet-bulb thermometer with a moist wick, the same idea as the damp cotton strip.
- Humid air slows evaporation, so the damp side cools less and the gap is smaller.[^2] In fully saturated air evaporation stops and both readings match (Met Office page above), which is why a tie is a valid result.
- Wind alone cannot cool a dry object below the air temperature.[^3] The dry thermometer starts at room temperature, so waving leaves it there.
- The body cools itself through sweating, which depends on evaporation.[^4]

## 📝 Changelog

- **v3.1** — Clarify steps 2, 3 and 4. Correct the English wording of the challenges and building steps 4 and 5.
- **v3.0** — Add a simpler start and a link to *A homemade flask*. Set the time to 30 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Evaporative cooling* and revise the trial instructions.
- **v1.2** — Add checked-science sources and tighten the wrapping, swapping and repeat steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Evaporative cooling* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What are wet bulb temperatures and what they are used for?, Met Office. <https://www.metoffice.gov.uk/blog/2025/what-wet-bulb-temperatures-are-and-what-they-are-used-for>. "As air flows over the wet surface, water begins to evaporate, drawing heat from the thermometer and causing the temperature reading to drop." Fetched 2026-12-15.

[^2]: Temperature - Dry Bulb/Web Bulb/Dew Point, US National Weather Service. <https://www.weather.gov/source/zhu/ZHU_Training_Page/definitions/dry_wet_bulb_definition/dry_wet_bulb.html>. "The evaporation is reduced when the air contains more water vapor." Fetched 2026-12-15.

[^3]: Cold weather FAQs, US National Weather Service. <https://www.weather.gov/safety/cold-faqs>. "The inanimate object will not cool below the actual air temperature." Fetched 2026-12-24.

[^4]: What are wet bulb temperatures and what they are used for?, Met Office. <https://www.metoffice.gov.uk/blog/2025/what-wet-bulb-temperatures-are-and-what-they-are-used-for>. "the body’s ability to cool itself through sweating becomes compromised when evaporation is limited" Fetched 2026-12-24.
