# 🌡️ Temperature at two heights

Ages 7–12, about 40 minutes: 15 minutes to build, two 10-minute waits and the swap. Where will the morning be warmer: 5 cm above the grass or 100 cm above it? The child reads both thermometers, then swaps them to check that the difference follows the height and not the thermometer. The [garden dew](../garden-dew/README.md) lab also follows the night cooling of grass, but it looks for dew drops on a map. Here the child measures air temperature at two heights.

## 🧪 Family trial

Use a mown lawn in the family garden or a park with permission, open to the sky and away from trees and walls. Provide two identical outdoor thermometers about 25 cm long without mercury, one 150 cm bamboo pole with a pointed tip, four rubber bands 7 cm long when laid flat, 10 cm of paper tape, a tape measure, a marker that writes on bamboo and a watch or phone.

1. Lay the pole on the ground and draw lines 20, 25 and 120 cm from the tip.
2. Wrap the tape round the 20 cm line. Put each rubber band over the blunt end, cross it and put it over again, so it goes round the pole twice. Two bands sit just above the 25 cm line and two above the 120 cm line, 10 cm apart in each pair.
3. Slide a thermometer under each pair, bulb towards the tip and level with the line, scale facing out. The bands must not cover the bulb.
4. Write a guess in °C for all three rows before the first reading.
5. Go out in the morning after a clear, still night, when it is light but before the Sun shines on the grass. The adult pushes the pole in to the tape. The lower bulb is then 5 cm and the upper one 100 cm above the grass.
6. Step back two paces, wait 10 minutes, read and write the lower thermometer and straight after it the upper one.
7. Slide both thermometers out, swap them, step back, wait 10 more minutes and read the lower one again. A reading close to the first row shows that the thermometers did not cause the difference.

Kept the same: both thermometers, pole, bands, spot, shade, side of the scale and waiting time. Changed: the height. The upper bulb is at 100 cm so that a seven-year-old can read the scale level and swap the thermometers without a ladder or the adult. A cloudy or windy night, a spot under a tree or a bright morning can shrink the difference or remove it. Record such a morning as a result, not as a failed test. The older child's challenge slides the upper bulb to 50 cm above the grass, guesses and reads both again.

**Limits of the measurement.** The thermometers have no shield, so they also lose heat to the open sky and may read below the true air temperature. The swap shows a difference between the two thermometers, not this shared error. The 10-minute wait is a planning estimate, not a measured response time. If the column still moves, wait longer.

**Safety.** The adult stays outside with the child the whole time, carries the pointed pole upright, pushes it in and pulls it out. Stop in rain, wind or on slippery ground. Check the rules and permission for the site. Do not use a mercury thermometer. No fire, water or electricity is involved.

**Estimated budget.** Two garden thermometers cost roughly CZK 100–200 together and are reusable tools shared with other labs. The pole, bands and tape are reused or cost about CZK 30. These are planning estimates with no price survey.

## 📐 Geometry

The [model](scripts/ground_level_cold.py) reads [centimetres](dimensions.yaml). Running `make model ground-level-cold` measured the following.

| Measurement                               | Value    |
| ----------------------------------------- | -------- |
| Pole length                               | 150 cm   |
| Pole in the lawn                          | 20 cm    |
| Pole above the grass                      | 130 cm   |
| Lower bulb height                         | 5 cm     |
| Upper bulb height                         | 100 cm   |
| Distance between bulbs                    | 95 cm    |
| Lowest bulb surface above ground          | 3.90 cm  |
| Grass tip height                          | 3 cm     |
| Thermometer length                        | 25 cm    |
| Plate top, upper thermometer, above grass | 123.5 cm |
| Tape needed to wrap the pole              | 9.0 cm   |
| Doubled band stretched on the bare pole   | 1.08×    |
| Doubled band stretched over the plate     | 2.05×    |

The thermometers are modelled as flat plates 6 cm wide and 25 cm long with the bulb 1.5 cm above the bottom of the plate. Commercial thermometers differ, so check that the plate fits under the bands and that the bulb stays free.

The checks establish static fit. The grip of the bands on the pole, the cooling of the grass, the size of the temperature difference, the response time of the thermometers and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- On a clear, calm night the ground loses heat by radiation and cools.[^1]
- The coldest air forms near the ground and, being heavier than the air above, stays there, so temperature rises with height.[^2][^3] The page does not give the size of the difference, and the card does not state one either.
- Frost often covers grass and cars.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Temperature inversion*. Set the suggested age to 7–12 instead of 8–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Temperature at two heights* and revise the trial instructions.
- **v1.0** — Introduce *Temperature at two heights* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "The radiation of heat away from the ground is the cause of this drop." Fetched 2026-12-15.

[^2]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "The coldest air, therefore, forms near the ground, and being heavier than the air above it remains there." Fetched 2026-12-15.

[^3]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Meteorologists call this a surface temperature inversion." Fetched 2026-12-15.

[^4]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Depositional frost covers the vegetation, cars, etc. with ice crystal patterns (treelike branching pattern)." Fetched 2026-12-15.
