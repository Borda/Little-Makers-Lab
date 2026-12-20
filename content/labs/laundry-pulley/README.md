# 🧦 Laundry pulley

Which end brings a sock back to you? This tabletop model uses one open string and a stationary cup to show how the two sides of a clothesline can move in opposite directions. Allow about 15 minutes for ages 7–12 with an adult.

## 🧪 Family trial

1. Choose a smooth indoor table. An adult holds a plastic cup upright. Lay the middle of the string against the back of its base and bring the two ends towards you, level with one another. Straighten both sides without stretching the string.
2. Clip a light sock by its cuff halfway along the right straight section. Keep the sock outside the U, toe towards you and peg handles pointing into the gap. Check that the peg clears the other strand.
3. Predict the sock’s movement in all three rows. Try no pull, then a 3 cm pull towards you on the left end, then the same pull on the right. Leave the other end free. Use the ruler beside the end that moves. Keep the cup, table, grip point and sock the same. Return the ends to their starting line after each observation.
4. Record an arrow towards or away from you, or 0 if the sock stayed still. Compare the rows with the predictions. If the string catches, stop pulling, release the ends and check for a snag or a trapped strand before resetting.

A family trial still needs to check friction, whether the peg grips the sock without slipping and whether a child can reset the line independently. No physical build, motion simulation or child trial is recorded.

## 📐 Geometry

The [model](scripts/laundry_pulley.py) uses the [dimensions in centimetres](dimensions.yaml). A 0.3 cm cord runs around the 7 cm base, rising slightly over the lower jaw. Its sampled centreline measured 49.999 cm for the nominal 50 cm string in all three poses. The 6 cm peg clears the opposite strand by 1.75 cm. The minimum front-to-back gaps between the cup and laundry bounds were 3.62 cm at rest, 0.62 cm after a left pull and 6.62 cm after a right pull. Only the starting pose remains in the scene.

The checks assume a flat sock and equal travel along a taut line. The peg represents the grip location. Its spring and the fabric are static.

## 🧰 Supplies and safety

Reuse a sock, peg, plastic cup, ruler and pencil. Budget an estimated CZK 0–10 for a short piece of string from household supplies and CZK 0 for borrowed tools. These are planning estimates with no retail purchase assumed.

[Health Canada’s guidance on toy cords](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html) identifies the strangulation risk. An adult stays at the table, keeps the line away from necks and toddlers and puts it away after use. Leave the ends loose and never wrap them around fingers or tie them together.

## 🔬 Checked science

- Routing the string around a guide redirects the pull. The two straight sections travel in opposite directions in this U-shaped setup. A rotating clothesline pulley serves as the guide in the everyday example.[^1]
- Cords can wrap around a child's neck, so the adult keeps the string away from necks and puts it away after use.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Laundry pulley* and revise the trial instructions.
- **v1.1** — Fit the string snugly round the cup, align its ends and reset the sock before reversing the pull.
- **v1.0** — Introduce *Laundry pulley* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Powerful Pulleys, TeachEngineering. <https://www.teachengineering.org/lessons/cub_simple_lesson05>. "A simple machine that changes the direction of a force, often to lift a load." Fetched 2026-12-20.

[^2]: Safety tips for specific toy types, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html>. "Long cords, strings or ribbons can wrap around a child’s neck and cause strangulation." Fetched 2026-12-20.
