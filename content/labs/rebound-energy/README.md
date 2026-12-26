# ⚽ Energy in a bounce

How high does a ball climb after its first, second and third bounce when it is dropped from 60 cm? The child sticks up three guesses, moves each strip to the height reached and compares the gaps. Ages 7–12, about 20 minutes.

## 🧪 Family trial

Drop the same bouncy ball without a push beside a vertical scale fixed to a wall above a level, hard indoor floor. Keep the floor, starting height, ball and viewpoint fixed. The child works alone after an adult has fixed the scale. Three numbered strips of tape start as guesses. The child watches one bounce per drop, moves the upper edge of its strip to the lowest point of the ball at the peak and drops again until the strip fits. The strips stay on the wall as the exhibit. Slow-motion footage is optional and lets the child follow all three peaks in one drop. Kneel so that the eyes are near the strip, because parallax changes the reading. [Millersville University’s bouncing ball experiment](https://www.millersville.edu/mathphysics/experiment-of-the-month/045/) models the energy lost over successive bounces of a ball. Here the child compares peak heights as a measure of the energy remaining.

## 🏠 Supplies and site

Choose a clear, dry indoor floor. An adult attaches the measure securely and checks for nearby people and breakables. Release the ball gently and stop if it rolls out of the cleared area. Hold the ball 5 cm from the wall so that it does not brush the wall. Estimated expendables cost CZK 5–15 for tape and scrap paper. Reuse or borrow a ball and metre measure. A phone is optional.

## 📐 Model

The [scene](scripts/rebound_energy.py) checks the scale zero against the floor and the [6 cm ball](dimensions.yaml) at floor contact and both release heights. The scale zero matched the floor, and the ball bottom measured 0, 60 and 80 cm with 5.5 cm lateral clearance from the scale and 4.9 cm between the ball and the strips. The opening shows the ball at rest on the floor, with the start strip at 60 cm and three example guesses at 30, 24 and 18 cm. The three peaks in the comparison drawing are schematic. Bounce heights, use by children and printed legibility await a family trial.

## 🔬 Checked science

- Falling turns height into motion energy: the gain in motion energy equals the loss in height energy.[^1]
- In a collision that is not perfectly elastic, the system loses motion energy, and the lost part goes into squashing and into heat and sound.[^2] The source's example is a car and a truck, not a ball. A ball follows the same rule, and the card's wording is a simplified model.

## 📝 Changelog

- **v3.1** — Bring the build closer in the opening picture.
- **v3.0** — Add a simpler start and a link to *Craters in sand*. Redraw the illustrations in the shared style. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Energy in a bounce* and revise the trial instructions.
- **v1.2** — Replace inaccessible sources for *Energy in a bounce* and update the supporting notes.
- **v1.2** — Add checked-science sources and reword the slow-motion video step and the bounce explanation.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Energy in a bounce* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, section 8.3 Conservation of Energy, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy>. "This increase in kinetic energy equals the decrease in the gravitational potential energy". Fetched 2026-12-15.

[^2]: University Physics Volume 1, section 9.4 Types of Collisions, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/9-4-types-of-collisions>. "converted some of the initial kinetic energy to other forms (presumably the deformation of the car and truck and some heat and sound)". Fetched 2026-12-15.
