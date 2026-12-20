# 🌧️ Bottle rain gauge

Can the child use three equal water doses to check that a bottle gauge has an evenly spaced scale? Ages 7–12 with an adult, about 20 minutes. The [water clock](../water-clock/README.md) compares a falling level over time. Here the child controls the added volume and checks the distance between marks.

## 🧪 Trial and sources

Build and calibrate indoors at a level table. Use a clean, clear PET bottle with a straight, smooth cylindrical section at least 8 cm tall and about 8 cm across. An adult cuts around the straight wall below the shoulder, removes any burrs and covers the whole edge with tape. Keep the bottom intact. Follow the [family water guidance](../../guide/langs/en.md#-taking-the-workshop-outside). Stop to wipe spills immediately and reset if the bottle tips or loses water.

The [Met Office bottle gauge](https://weather.metoffice.gov.uk/learn-about/met-office-for-schools/other-content/other-resources/weather-station/rain-gauge) levels the bottom and adds a scale. This version fills above the irregular bottom first, marks that waterline as zero and keeps the opening and measuring section the same diameter. After each measured 50 ml dose, let the water settle and mark the surface from eye level. Use the same bottle and measuring cup throughout. Compare the three adjacent rises. A difference of a millimetre or two could reflect reading or pouring variation. Check the original readings before deciding the bottle tapers.

For an optional local rain observation, leave the water at zero, stand the collector upright on level ground in a permitted, open garden away from roofs, trees and paths, and brace it with two reused bricks. Use a nearby dry indoor trial whenever stormy weather is expected. Go inside immediately at thunder and retrieve the gauge only if conditions are safe. Read the depth above zero with a ruler, away from splashes. Report it as a rough local estimate. Evaporation, splash and wind affect an open bottle. The [Met Office description of operational gauges](https://weather.metoffice.gov.uk/guides/observations/how-we-measure-rainfall) describes a specialised collecting rim and a separate receiver. See also [National Weather Service lightning guidance](https://www.weather.gov/safety/lightning-safety-overview).

**Estimated budget.** CZK 0–20 in tape and water using a bottle from recycling. Borrow a graduated kitchen cup, ruler and marker. No purchases or current prices recorded.

## 📐 Geometry

The [model](scripts/rain_gauge.py) uses [centimetres](dimensions.yaml) and the stated 50 ml dose. Its upper section is 8 cm across, its base transition ends at 1.2 cm and its zero lies at 2 cm. Amounts in the irregular base are outside the scale. The modeled cross section is 49.11 cm², giving three 10.18 mm rises of 50 ml each and 5.95 cm clearance below the rim after the last dose. The final water surface meets the last mark. A physical family trial is needed to check the assembled gauge, edge protection, mark precision and print use.

## 🔬 Checked science

- A straight-sided cylinder has the same base area at every height, so equal doses of water make equal rises.[^1] The rule fails in a bottle that narrows or bulges, which is why the card tells the child to check the three gaps.
- A bottle gauge needs a flat bottom to measure rainfall properly.[^2] The Met Office fills the bottom with jelly. The card instead covers the uneven base with water and marks that level as zero, which is a design choice and not a quoted method.
- An open collector loses water to evaporation.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Bottle rain gauge* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Reword the prediction question to ask about the first, second and third dose.
- **v1.0** — Introduce *Bottle rain gauge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Prealgebra 2e, section 9.6 Solve Geometry Applications: Volume and Surface Area, OpenStax. <https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area>. "can also be used to find the volume of a cylinder" (the page states V = Bh, base area times height, for the rectangular solid and the cylinder). Fetched 2026-12-15.

[^2]: Make your own rain gauge, Met Office. <https://weather.metoffice.gov.uk/learn-about/met-office-for-schools/other-content/other-resources/weather-station/rain-gauge>. "Your bottle needs a flat bottom to be able to measure the rainfall properly." Fetched 2026-12-15.

[^3]: How we measure rainfall, Met Office. <https://weather.metoffice.gov.uk/guides/observations/how-we-measure-rainfall>. "The entrance to the gauge through the funnel is narrow to avoid debris clogging the mechanism and undesirable evaporation in hot weather." Fetched 2026-12-15.
