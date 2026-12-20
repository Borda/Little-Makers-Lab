# 🌍 Day and night with a torch

## 🧪 Family trial

When will the town lose direct light, and when will it get it back? At a table indoors, seat a pale opaque ball in a sturdy plastic cup. If it tips or rolls out, try a wider base with an opening still narrower than the ball. Mark a town on tape at the widest part of the ball. Save the second piece for the opposite town in the last challenge.

1. Predict the light at the start, after half a turn and after a full turn. Use a sun for day and a crescent for night. These are recording symbols. The experiment does not track the Moon.
2. An adult holds a wide, low beam level with the dot, facing it directly. Keep the beam, cup and room lighting steady. Watch from above at a slant, moving around the cup to see the dot while keeping faces clear of the beam.
3. Turn the ball gently from the top, keeping the dot at the same height. Stop twice, first with the town facing away and then back at the start. Compare the tape around the dot with its surroundings at each stop. Record any unclear result. For a fresh run, dim stray room light and repeat all three observations.

Allow about 15 minutes. Estimated additional cost is CZK 0 with scrap tape and an existing or borrowed ball, cup, marker and AA torch with batteries. No purchases, print tests or family trials have been recorded.

## 📐 Geometry

The [model](scripts/day_and_night.py) uses a [12 cm ball and a 7 cm tall cup](dimensions.yaml). The 7.2 cm opening supports the ball with 1.20 cm below the rim. The lens sits 10.00 cm from the nearest surface. The cup and torch sizes illustrate one arrangement.

The mesh check found the centre of the town mark 11.80 cm above the table at all three stops. Measured from the ball centre along the beam, its position was −5.98 cm, +5.98 cm and −5.98 cm. The render shows the starting position with the adult’s hand omitted. These checks cover fit and orientation. Stability while turning, actual light contrast and visibility of the mark still need a physical trial.

## 💡 Science and precautions

[NASA’s Earth rotation activity, page 13](https://assets.science.nasa.gov/content/dam/science/hpd/heat/teacher-lessons/Why%20Do%20We%20Have%20Seasons_%20by%20Tanya%20Anderson_0.pdf?emrc=6aea048fe40bc#page=13) follows a marked location as Earth spins in sunlight. Here a cup replaces the axis through the sphere. The mark stays at the equator and the torch stays close. Use the model for the sequence of daylight and darkness only. The width of the bright patch cannot tell us the length of a real day.

The [Swiss Federal Office of Public Health](https://www.bag.admin.ch/en/light-lighting-and-screens) advises keeping torch beams away from eyes. An adult holds the torch, uses the lowest steady setting and switches it off at any glare. Use AA cells and check the cover before starting, because [CPSC lists other battery sizes, such as AAA, as a swallowing hazard for young children](https://www.cpsc.gov/s3fs-public/buttonbattery.pdf).

## 🔬 Checked science

- Earth's spin turns each place toward the Sun (day) and then away from it (night).[^1] The card turns a ball in front of a torch. The real Sun is far away and its light arrives as nearly parallel rays.
- The Sun appears at dawn because Earth spins towards the east.[^2]
- One day-night cycle on Earth takes about 24 hours, so one full turn of the ball brings one sunrise.[^3] The ball's turn is a model of a day, not a clock. A solar day is only about 24 hours.
- A satellite that flies from pole to pole passes over new places as Earth turns under it.[^4]
- Never aim an LED torch at someone's eyes.[^5]
- Batteries other than button cells are also a swallowing hazard for young children, so the torch cover must stay closed.[^6] The source names AAA cells and is written for parents. Checking the torch cover is a design precaution that follows from it.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Day and night* and revise the trial instructions.
- **v2.0** — Add a satellite pole-to-pole challenge and add checked-science sources.
- **v1.0** — Introduce *Day and night* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The sun in the sky, Space Weather Explorers, University of California, Berkeley. <https://spaceweather.ssl.berkeley.edu/monday/the-sun-in-the-sky/>. "The Earth always has a day and night side, and as the Earth spins once per day we move in and out of the sunlight." Fetched 2026-12-20.

[^2]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "The Earth spins to the east, which is why the Sun appears in the eastern sky at dawn." Fetched 2026-12-15.

[^3]: How Long Is One Day on Other Planets?, NASA Space Place. <https://spaceplace.nasa.gov/days/en/>. "On Earth, a solar day is around 24 hours." Fetched 2026-12-15.

[^4]: Why Do Satellites Have Different Orbits?, NOAA NESDIS. <https://www.nesdis.noaa.gov/about/k-12-education/satellites-technology/why-do-satellites-have-different-orbits>. "Earth rotates under these satellites as they move from pole to pole." Fetched 2026-12-15.

[^5]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.

[^6]: How Much Do You Know About Button Battery Safety?, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/buttonbattery.pdf>. "Other sizes, such as AAA batteries, are also an ingestion hazard and should be kept out of reach of young children." Fetched 2026-12-15.
