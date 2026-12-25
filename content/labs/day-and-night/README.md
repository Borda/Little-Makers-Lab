# 🌍 Day and night with a torch

## 🧪 Family trial

How far does a town turn before it loses the direct light? At a table indoors, seat a pale opaque ball in a sturdy plastic cup. If it tips or rolls out, try a wider base with an opening still narrower than the ball. The child marks a town on a 3 cm strip of tape at the widest part of the ball. The second short strip marks another town in the 10–12 challenge and the 15 cm strip holds the torch.

1. An adult checks the battery cover, lays the torch on a pile of books about 10 cm high, tapes it down about 10 cm from the ball and switches it on at its lowest setting. Change the pile until the beam meets the dot. A torch that lies still needs no hand and keeps the light the same for every stop. The child sits at the side, away from the beam.
2. Predict the light after a quarter, a half and a full turn. Use a sun for day and a moon for night. These are recording symbols. The experiment does not track the Moon.
3. Turn the ball gently from the top, keeping the dot at the same height. The three stops follow what the child sees: the dot faces the child, then away from the torch, then the torch again. The order also fixes the direction of the turn. Lean over to see the dot at the half turn. If the dot sits right at the edge of the light at the quarter turn, draw both symbols.
4. For a fresh run, point the dot at the torch again and clear the table of old guesses.

In the 10–12 challenge the two towns stand a quarter turn apart. The town that comes out of the dark first depends on the direction of the turn, so the second run in the other direction swaps the order.

Allow about 15 minutes. Estimated additional cost is CZK 0 with scrap tape and an existing or borrowed ball, cup, books, marker and AA torch with batteries. No purchases, print tests or family trials have been recorded.

## 📐 Geometry

The [model](scripts/day_and_night.py) uses a [12 cm ball and a 7 cm tall cup](dimensions.yaml). The 7.2 cm opening supports the ball with 1.20 cm below the rim. The lens sits 10.00 cm from the nearest surface. The torch body rests on a 10 cm pile of books with its head beyond their edge, which puts the beam level with the middle of the ball. The cup, torch and book sizes illustrate one arrangement.

The mesh check found the centre of the town mark 11.80 cm above the table at the start and at all three stops. Measured from the ball centre along the beam, its position was −5.98 cm at the start, 0.00 cm after a quarter turn, +5.98 cm after a half and −5.98 cm after a full turn. At the quarter turn it lay 5.98 cm towards the child.

A nearby lamp lights less than half of the ball. By calculation, light from the edge of the modelled lens reaches about 78° from the point that faces the torch, so a dot at 90° lies about 12°, or 1.3 cm along the surface, beyond the light. A torch placed much further away or a turn that stops short brings the dot closer to the edge. These checks cover fit and orientation. Stability while turning, actual light contrast and visibility of the mark still need a physical trial.

## 💡 Science and precautions

A cup replaces the axis through the sphere. The mark stays at the equator and the torch stays close. Use the model for the sequence of daylight and darkness only. The width of the bright patch cannot tell us the length of a real day.

The [Swiss Federal Office of Public Health](https://www.bag.admin.ch/en/light-lighting-and-screens) advises keeping torch beams away from eyes. An adult fixes the torch low on the books, uses the lowest steady setting and switches it off at any glare. Use AA cells and check the cover before starting, because [CPSC lists other battery sizes, such as AAA, as a swallowing hazard for young children](https://www.cpsc.gov/s3fs-public/buttonbattery.pdf).

## 🔬 Checked science

- Earth's spin turns each place toward the Sun (day) and then away from it (night).[^1] The card turns a ball in front of a torch. The real Sun is far away and its light arrives as nearly parallel rays.
- The Sun appears at dawn because Earth spins towards the east.[^2]
- One day-night cycle on Earth takes about 24 hours, so one full turn of the ball brings one sunrise.[^3] The ball's turn is a model of a day, not a clock. A solar day is only about 24 hours.
- A satellite that flies from pole to pole passes over new places as Earth turns under it.[^4]
- Never aim an LED torch at someone's eyes.[^5]
- Batteries other than button cells are also a swallowing hazard for young children, so the torch cover must stay closed.[^6] The source names AAA cells and is written for parents. Checking the torch cover is a design precaution that follows from it.

## 📝 Changelog

- **v4.1** — Correct the English wording of the supplies, the explanation, the adult help, the link to the next lab, the headings and step 4. Redraw the walkthrough.
- **v4.0** — Add a simpler start and a link to *Pencil sundial*. Redraw the illustrations in the shared style. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Day and night* and revise the trial instructions.
- **v2.0** — Add a satellite pole-to-pole challenge and add checked-science sources.
- **v1.0** — Introduce *Day and night* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The sun in the sky, Space Weather Explorers, University of California, Berkeley. <https://spaceweather.ssl.berkeley.edu/monday/the-sun-in-the-sky/>. "The Earth always has a day and night side, and as the Earth spins once per day we move in and out of the sunlight." Fetched 2026-12-20.

[^2]: Sunshine and Shadows, UCAR Center for Science Education. <https://scied.ucar.edu/activity/sunshine-shadows>. "The Earth spins to the east, which is why the Sun appears in the eastern sky at dawn." Fetched 2026-12-15.

[^3]: How Long Is One Day on Other Planets?, NASA Space Place. <https://spaceplace.nasa.gov/days/en/>. "On Earth, a solar day is around 24 hours." Fetched 2026-12-15.

[^4]: Why Do Satellites Have Different Orbits?, NOAA NESDIS. <https://www.nesdis.noaa.gov/about/k-12-education/satellites-technology/why-do-satellites-have-different-orbits>. "Earth rotates under these satellites as they move from pole to pole." Fetched 2026-12-15.

[^5]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.

[^6]: How Much Do You Know About Button Battery Safety?, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/buttonbattery.pdf>. "Other sizes, such as AAA batteries, are also an ingestion hazard and should be kept out of reach of young children." Fetched 2026-12-15.
