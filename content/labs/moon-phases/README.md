# 🌙 Phases of the Moon

A child resting a ball on a cardboard tube can let go to sketch each view. [NASA’s Moon phases guide](https://science.nasa.gov/moon/moon-phases/) explains how the changing view of the sunlit hemisphere produces the phases. This model adapts [Stanford Solar Center’s ball activity](https://solar-center.stanford.edu/activities/MoonPhases/Teaching-Moon-Phases.pdf) to a seated observer and three stops on a table. The drawings record the shape of the bright patch on the ball itself. A shadow cast on the table is a different observation.

## 🧪 Family trial

Use a dim room and a clear, stable table. An adult positions a shaded, warm white desk lamp to the left, directing the light across the table and away from faces. Keep the cord clear and switch off if anyone experiences glare. The low-intensity warm light is a design choice. For an LED lamp, follow the Swiss Federal Office of Public Health’s advice to keep the LED chip out of direct view.[^4]

Sketch the predictions first. Keep the same ball, stand, seat, eye height, lamp setting and room light. Move the stand in an arc within reach. Look diagonally left, straight ahead and diagonally right in turn. Draw the lit shape from each position, then compare it with the prediction. Try the intermediate view between the first two positions. If the dark side looks bright too, check for stray light or a translucent ball before repeating the whole sequence.

Reuse one clean toilet roll tube and a matt, opaque white ball about 12 cm across. Borrow the ball, pencil and lamp if needed. Estimated new spending with these supplies on hand is CZK 0. No purchases or prices have been verified. Allow about 20 minutes for ages 7–12 with an adult.

## 📐 Geometry

The [model](scripts/moon_phases.py) uses a 10 cm tube with a 4 cm opening. The 12 cm ball rests on the inner rim, with its centre 6.00 cm from each rim point and 15.66 cm above the table. The [example dimensions](dimensions.yaml) place the ball centre 34 cm from the eye at every stop. These distances illustrate a convenient setup. The family can choose a comfortable reach.

The Blender fit check measured the angle at the ball between the observer and the centre of the light. The three positions gave 128.5°, 76.7° and 43.0° respectively. The extra position halfway between the first two gave 98.4°. The saved model shows the middle stop from an outside camera. The overhead drawing marks the child's viewpoint with an eye.

The nearby lamp gives diverging rays, so the middle view need not show exactly half a disc. This model checks placement only. The contrast, stand stability, print legibility and usability for a child still need a family trial.

## 🔬 Checked science

- The Sun always lights half of the Moon.[^1]
- The phases come from how much of that lit half we see as the Moon orbits Earth.[^2]
- Do not look into an LED light at close range.[^3] The source states this for LED flashlights. For household LED lamps it advises a distance of at least 20 cm, so the card aims the lamp across the table and away from eyes.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Phases of the Moon* and revise the trial instructions.
- **v1.1** — Update the LED lighting reference to Swiss public health guidance.
- **v1.1** — Add checked-science sources on lit halves and LED lamp distance.
- **v1.0** — Introduce *Phases of the Moon* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: LED lamps and LED lighting systems, Swiss Federal Office of Public Health, Fact sheet - LED lamps, p. 2. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "If possible, arrange light fixtures, table lamps, reading lamps and bedside lamps with a visible LED chip, such that the chip is not seen directly." Fetched 2026-12-20.

[^1]: Moon Phases, NASA Science. <https://science.nasa.gov/moon/moon-phases/>. "The Sun always illuminates half of the Moon while the other half remains dark…" Fetched 2026-12-15.

[^2]: Moon Phases, NASA Science. <https://science.nasa.gov/moon/moon-phases/>. "how much we are able to see of that illuminated half changes as the Moon travels through its orbit…" Fetched 2026-12-15.

[^3]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "You should never look directly into the light beam of an LED flashlight when it's close to you." Fetched 2026-12-15.
