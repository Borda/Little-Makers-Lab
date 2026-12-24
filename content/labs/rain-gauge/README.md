# 🌧️ Bottle rain gauge

Can the child use three equal water doses to check that a bottle gauge has an evenly spaced scale? Ages 7–12, about 20 minutes. An adult cuts the bottle and tapes the cut. The child does the rest. The [water clock](../water-clock/README.md) compares a falling level over time. Here the child controls the added volume and checks the distance between marks.

## 🧪 Trial and sources

Build and calibrate indoors at a level table. Use a clean, clear PET bottle with a straight, smooth section about 8 cm across that reaches at least 11 cm above the table. An adult cuts there, removes any burrs and folds tape over the whole edge. Keep the bottom intact. Paper tape takes marker ink and serves for both the rim and the 8 cm scale strip. Wipe spills immediately and return to zero if the bottle tips or loses water.

The gauge starts with about 2 cm of water, so the bumps of the base lie below zero. After each measured 50 ml dose, let the water settle and mark the surface from eye level. Use the same bottle and measuring jug throughout. A jug without a 25 ml mark can be replaced by a 5 ml spoon, ten times for a dose and five times for the older challenge. A difference of a millimetre or two between gaps could reflect reading or pouring variation. Check the original readings before deciding the bottle tapers.

The last building stage takes the gauge into real rain. Its opening and its measuring section are equally wide, so the rise above zero is the rain depth in millimetres. Stand it on level ground in a permitted open place, away from trees and roofs,[^4] and wedge it with stones on both sides. Stay indoors at thunder[^5] and fetch the gauge only when it is safe. Read it straight after the rain. Splash, wind and evaporation affect an open bottle, so report a rough local estimate.

The opening, the step pictures and the close-up of the ruler do not show the measured result. The close-up shows an example gap of 14 mm.

**Estimated budget.** CZK 0–20 in tape and water using a bottle from recycling. Borrow a measuring jug, ruler and marker. No purchases or current prices recorded.

## 📐 Geometry

The [model](scripts/rain_gauge.py) uses [centimetres](dimensions.yaml) and the stated 50 ml dose. Its upper section is 8 cm across, its base transition ends at 1.2 cm and its zero lies at 2 cm. The strip runs from 1 to 9 cm above the table and holds every mark. Amounts in the irregular base are outside the scale. The modeled cross section is 49.11 cm², giving three 10.18 mm rises of 50 ml each and 5.95 cm clearance below the rim after the last dose. The scene stops at zero with the first dose waiting in a jug. A physical family trial is needed to check the assembled gauge, edge protection, mark precision and print use.

## 🔬 Checked science

- The volume of a cylinder is its base area times its height, so equal doses of water make equal rises where the bottle is equally wide.[^1] The same dose climbs higher in the narrow neck, which follows from the same formula.
- A bottle gauge needs a flat bottom to measure rainfall properly.[^2] The Met Office fills the bottom with jelly. The card instead covers the uneven base with water and marks that level as zero, which is a design choice and not a quoted method.
- Rainfall is measured in millimetres.[^3]
- A rain gauge stands in the open, away from trees.[^4] The distance from roofs and the stones are design choices.
- There is no safe place outside when thunderstorms are near.[^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Water in snow*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Bottle rain gauge* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Reword the prediction question to ask about the first, second and third dose.
- **v1.0** — Introduce *Bottle rain gauge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: Make your own rain gauge, Met Office. <https://weather.metoffice.gov.uk/learn-about/met-office-for-schools/other-content/other-resources/weather-station/rain-gauge>. "Find a place outside to put your rain gauge. It must be open and away from trees." Fetched 2026-12-24.

[^5]: Overview: Lightning Safety, National Weather Service. <https://www.weather.gov/safety/lightning-safety-overview>. "There is no safe place outside when thunderstorms are in the area." Fetched 2026-12-24.

[^1]: Prealgebra 2e, section 9.6 Solve Geometry Applications: Volume and Surface Area, OpenStax. <https://openstax.org/books/prealgebra-2e/pages/9-6-solve-geometry-applications-volume-and-surface-area>. "The formula for the volume of a rectangular solid, V = B h, can also be used to find the volume of a cylinder." Fetched 2026-12-24.

[^2]: Make your own rain gauge, Met Office. <https://weather.metoffice.gov.uk/learn-about/met-office-for-schools/other-content/other-resources/weather-station/rain-gauge>. "Your bottle needs a flat bottom to be able to measure the rainfall properly. Pour a few centimeters of jelly into the bottle" Fetched 2026-12-24.

[^3]: How we measure rainfall, Met Office. <https://weather.metoffice.gov.uk/guides/observations/how-we-measure-rainfall>. "a mechanism records an event each time a rainfall increment of 0.2 mm has been detected" Fetched 2026-12-24.
