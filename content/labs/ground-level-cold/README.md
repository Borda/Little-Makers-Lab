# 🌡️ Temperature at two heights

Ages 8–12 with an adult, about 30 minutes including two 5-minute waits. Which thermometer shows more °C early on a clear, calm morning: one 5 cm above the grass or one at 150 cm? The child reads both, then swaps them to show that the difference follows the height and not the thermometer. The [garden dew](../garden-dew/README.md) lab also follows the night cooling of grass, but it looks for dew drops on a map. Here the child measures air temperature at two heights with a real thermometer. The paper-only inversion table of the replaced lab moves into the third challenge: a thermometer at 50 cm gives a middle height to predict.

## 🧪 Family trial

Use a mown lawn in the family garden or a park with the adult's permission, open to the sky and out of the shade of trees and walls. Provide two identical outdoor thermometers (or window thermometers; borrowing them is fine), one 200 cm cane or broom handle, four strips of 15 cm tape, a 2 m tape measure and a pencil.

1. On the ground, measure 20 cm from the tip of the cane and tape a flag there. Mark 25 cm and 170 cm from the tip with the pencil.
2. Tape one thermometer with its bulb at the 25 cm mark and one with its bulb at the 170 cm mark. Each gets two strips over the plate and round the cane, bulb uncovered, scales facing the same side.
3. Go out early in the morning, before the Sun shines on the grass, after a night with a clear sky and no wind or rain. The adult stays outside with the child for the whole test and pushes the cane into the lawn up to the flag. Then the lower bulb is about 5 cm and the upper about 150 cm above the grass.
4. Wait 5 minutes, read both thermometers at the same time and write the readings in the table.
5. Swap the thermometers on the cane, wait 5 more minutes and write the lower reading again. If it matches the first lower reading, the thermometers are not the cause of the difference.

Kept the same: both thermometers, cane, tape, spot, shade, scale side and waiting time. Changed: the height. Read the scale at eye level from the same side. A cloudy or windy night, a spot under a tree or a bright morning can shrink the difference or remove it. Record such a morning as a result, not as a failed test.

**Why it differs.** On a clear night the grass sends heat upwards into the sky and cools. The air that touches it cools too. Cold air is denser, so it stays low and warmer air lies above it. Meteorologists call the layer where temperature rises with height an inversion. Geiger, Aron and Todhunter describe the strong temperature changes in the lowest metres in *The Climate Near the Ground*, and Stull explains radiation inversions in *Meteorology for Scientists and Engineers*. The card states the cause but not the size of the difference.

**Limits of the measurement.** Both thermometers see the open sky and lose a little heat by radiation, so they read slightly below the true air temperature. The error is similar for both and the swap row makes it visible. Real weather stations shield the thermometer. A child's thermometer shelter is a different experiment. The 5-minute wait is a planning estimate, not a measured response time.

**Safety.** The test happens in a garden or park lawn at dawn. The adult stays outside with the child the whole time, pushes in and pulls out the cane and decides when to stop: rain, wind, ice or wet slippery ground end the test. Check the rules and permission for the site. The cane has a pointed end and 2 m of reach, so only the adult carries it upright. No fire, water or electricity is involved. Thermometers with liquid should be alcohol or non-mercury types. Do not use a mercury thermometer.

**Estimated budget.** Two garden or window thermometers cost roughly CZK 100–200 together and are reusable tools shared with other labs. The cane is a borrowed or reused item, and the tape costs about CZK 10. These are planning estimates with no purchases or price survey. A digital thermometer with a probe can replace both.

## 📐 Geometry

The [model](scripts/ground_level_cold.py) reads [centimetres](dimensions.yaml). Running `make model ground-level-cold` measured the following.

| Measurement                      | Value (cm) |
| -------------------------------- | ---------- |
| Cane length                      | 200        |
| Cane in the lawn                 | 20         |
| Cane above the grass             | 180        |
| Lower bulb height                | 5          |
| Upper bulb height                | 150        |
| Distance between bulbs           | 145        |
| Lowest bulb surface above ground | 3.90       |
| Grass tip height                 | 3          |
| Thermometer length               | 25         |
| Plate top, upper thermometer     | 173.5      |
| Tape strip length                | 15         |
| Tape needed to wrap              | 11.9       |

The thermometers are modelled as flat plates 4 cm wide and 25 cm long with the bulb 1.5 cm above the bottom of the plate. Commercial thermometers differ, so a child must check that the plate, with the bulb uncovered, fits the cane and its two strips and that the top stays below the end of the cane. The tape length is an estimate of the loop round the cane and plate plus 1.5 cm of overlap.

The checks establish static fit. Cooling of the grass, the size of the temperature difference, the response time of the thermometers and completion by a child need a physical trial. No simulation or family results are recorded.

## 🔬 Checked science

- On a clear, calm night the ground loses heat by radiation and cools.[^1]
- The coldest air forms near the ground and, being heavier than the air above, stays there, so temperature rises with height.[^2][^3] The page does not give the size of the difference, and the card does not state one either.
- Frost often covers grass and cars, so the card's closing example now says that.[^4] The earlier example of a gardener covering low plants could not be sourced and was replaced.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Temperature at two heights* and revise the trial instructions.
- **v1.0** — Introduce *Temperature at two heights* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "The radiation of heat away from the ground is the cause of this drop." Fetched 2026-12-15.

[^2]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "The coldest air, therefore, forms near the ground, and being heavier than the air above it remains there." Fetched 2026-12-15.

[^3]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Meteorologists call this a surface temperature inversion." Fetched 2026-12-15.

[^4]: Dew and Frost Development, NOAA National Weather Service (weather.gov). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Depositional frost covers the vegetation, cars, etc. with ice crystal patterns (treelike branching pattern)." Fetched 2026-12-15.
