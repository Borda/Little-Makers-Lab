# 💧 Evaporative cooling

Which sensor cools more while both receive the same airflow? One probe is wrapped in damp cotton and its match in dry cotton. The child predicts a winner, fans both probes and compares the two readings. The [Met Office wet-bulb explanation](https://www.metoffice.gov.uk/blog/2025/what-wet-bulb-temperatures-are-and-what-they-are-used-for) describes the cooling and the [US National Weather Service](https://www.weather.gov/source/zhu/ZHU_Training_Page/definitions/dry_wet_bulb_definition/dry_wet_bulb.html) explains why humidity affects the difference.

## 🧪 Family trial

Use a dry, level table away from direct sun, radiators and strong draughts. Use matching water-resistant probes that display room temperature continuously. Set them at the same height with both sensors projecting freely at equal distances from the cardboard. Two equal strips from the same scrap control for the cloth itself. Wring out the damp cloth so water stays away from the displays. Start with matching bare readings, wrap the sensors and fan both from the front at once. Time two minutes and record both values. Repeat twice, alternating the damp side, with the sensors dried and returned to their starting conditions. Reuse the dry and damp wraps in their original roles. A tie is a valid result, especially in humid air or with whole-degree thermometers.

An adult helps secure and wrap the probes and handles any pointed tips. Stop and dry any spilled water. Follow the [family water guidance](../../guide/langs/en.md). Use borrowed kitchen probes and reused blocks, cloth and cardboard. Tape and water cost an estimated CZK 0–10 if already available. If no pair of suitable probes is available, a child can first compare the feel of identical damp and dry cloths at room temperature held against the backs of the hands while an adult fans them. That observation gives no temperature readings.

## 📐 Model

The [geometry check](scripts/evaporative_cooling.py) measured two matching 6 cm probes with 2.6 cm cloth wraps and 3 cm clearance to the support blocks. Both cuffs hang 2.42 cm above the table. The scene uses [representative dimensions](dimensions.yaml) and shows the fan before use. Airflow, temperature drop, timing and household probe behaviour have yet to be verified in a physical or family trial.

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Evaporative cooling* with Czech and English instructions, printable illustrations and a 3D assembly model.
