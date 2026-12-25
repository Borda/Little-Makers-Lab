# 🌙 Phases of the Moon

A child rests a ball on a cardboard tube, guesses the shape of the bright part at three places and checks each guess. NASA’s guide explains how the changing view of the sunlit half produces the phases.[^2] The build adapts the ball and lamp activity of the Stanford Solar Center[^5] to a seated observer and three places on a table. A shadow cast on the table is a different observation.

## 🧪 Family trial

Before the child starts, an adult puts the switched-off lamp about 60 cm to the child’s left, aims it across the table and away from faces, and keeps the cord clear. A shaded, warm white lamp of low intensity is a design choice. For an LED lamp, follow the Swiss Federal Office of Public Health’s advice to keep the LED chip out of direct view.[^4]

The child traces the tube six times on A4 paper, so every guess and result has a circle of the same size, about 4 cm across. The guesses come before the lamp is lit. The forearm laid from the table edge gives the distance of place 1, about 35 cm. Places 2 and 3 are the same forearm length from the chin. A chin on a fist keeps the eyes near the height of the ball centre and in one spot. Place 1 is nearer the lamp, place 2 straight ahead and place 3 further from the lamp. The hand slides the tube, not the ball. The child shades the dark part, then writes less than half, half or more in the table.

If the dark side looks bright too, close the curtains, move white things away or try a more opaque ball, then repeat all three places. A ball a little smaller or larger works while it sits firmly on the tube.

Reuse one clean toilet roll tube. Borrow the ball and lamp if needed. A plain white polystyrene ball is a cheap alternative. Estimated new spending with these supplies on hand is CZK 0. No purchases or prices have been verified. Allow about 20 minutes for ages 7–12: 5 for tracing and placing, 4 for guesses, 8 for three drawings and 3 for the table.

## 📐 Geometry

The [model](scripts/moon_phases.py) uses a 10 cm tube with a 4 cm opening. The 12 cm ball rests on the inner rim, with its centre 6.00 cm from each rim point and 15.66 cm above the table. The [example dimensions](dimensions.yaml) place the ball centre 35 cm from the eye at every place.

The Blender fit check measured the angle at the ball between the observer and the lamp stand. The three places gave 127.0°, 75.7° and 42.5°. The extra place halfway between the first two gave 97.1°. The opening shows the ball at place 1 from beside the child, so the lit shape in it matches none of the three results. The drawing beside the explanation is seen from above.

The nearby lamp gives diverging rays and lights a little less than half of the ball, so the middle view need not show exactly half a disc. This model checks placement only. The contrast, stand stability, print legibility and usability for a child still need a family trial.

## 🔬 Checked science

- The Sun always lights half of the Moon.[^1]
- The phases come from how much of that lit half we see as the Moon orbits Earth.[^2]
- Do not look into an LED light at close range.[^3] The source states this for LED flashlights. For household LED lamps it advises a distance of at least 20 cm, so the card aims the lamp across the table and away from eyes.

## 📝 Changelog

- **v3.1** — Clarify step 4. Correct the English wording of the challenges and step 2. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Moon’s near side*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Phases of the Moon* and revise the trial instructions.
- **v1.1** — Update the LED lighting reference to Swiss public health guidance.
- **v1.1** — Add checked-science sources on lit halves and LED lamp distance.
- **v1.0** — Introduce *Phases of the Moon* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Moon Phases, NASA Science. <https://science.nasa.gov/moon/moon-phases/>. "how much we are able to see of that illuminated half changes as the Moon travels through its orbit…" Fetched 2026-12-15.

[^5]: Teaching Moon Phases, Stanford Solar Center, p. 4. <https://solar-center.stanford.edu/activities/MoonPhases/Teaching-Moon-Phases.pdf>. "Tell participants that the ball models represent the Earth’s Moon." Fetched 2026-12-24.

[^4]: LED lamps and LED lighting systems, Swiss Federal Office of Public Health, Fact sheet - LED lamps, p. 2. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "If possible, arrange light fixtures, table lamps, reading lamps and bedside lamps with a visible LED chip, such that the chip is not seen directly." Fetched 2026-12-20.

[^1]: Moon Phases, NASA Science. <https://science.nasa.gov/moon/moon-phases/>. "The Sun always illuminates half of the Moon while the other half remains dark…" Fetched 2026-12-15.

[^3]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "You should never look directly into the light beam of an LED flashlight when it's close to you." Fetched 2026-12-15.
