# 🧵 Block and tackle

Compare the hand travel needed to raise the same light cardboard box by 5 cm. The empty spool travels with the box. In A the string attaches directly to the spool. In B it loops underneath the spool, with one end stationary. The existing [laundry pulley](../laundry-pulley/) compares the direction of travel and the [well winch](../well-winch/) counts crank turns.

## 🧪 Family trial

1. Tape a 30 cm ruler upright against a tall box on a cleared indoor table. Mark where the bottom of the smaller box starts and the 5 cm target.
2. An adult pierces two corresponding holes at the centres of opposite walls, 1 cm below the rim. Push a blunt round pencil through the first hole, the spool and the second hole. Centre the spool. Turn it to check free movement. A spare smooth dowel with rounded ends can replace the pencil if it passes through the spool with room to turn.
3. Predict the hand travel for each row. Tie the string around the centre of the spool for A. Begin when the line is just taut and the box rests on the table. Read the height of the hand's grip against the ruler. Keep the same grip and raise the box until its bottom reaches the 5 cm mark. Subtract the starting grip height from the final grip height.
4. Lower the box, untie the string and pass the middle under the spool for B. The adult holds one end fixed above its side of the spool. Keep the two rising strands vertical. Measure the grip travel and reset for a repeat. Keep the box, spool, ruler, rise and starting surface the same. Compare all three readings with the predictions.

## 📐 Geometry

The [model](scripts/movable_pulley.py) reads centimetres from [dimensions.yaml](dimensions.yaml). The 0.70 cm pencil has 0.075 cm nominal radial clearance in the card holes and 0.08 cm at the spool bore. A 3 cm spool in the 8 cm box has 2.32 cm clearance to either inside wall. In the ideal geometry, a 5 cm rise takes 5 cm of grip travel in A and 10 cm in B. The model checks the remaining straight strands at the 5 cm target and along the full stroke. Grip levels are illustrative. Spool slip, mounting strength and the family build and print trials are pending.

## 🧰 Supplies and safety

Reuse a small open box, an empty spool and a blunt pencil. Allow an estimated CZK 0–10 for the consumed string and tape. Borrow a ruler. These figures assume household stock. Stop if the box tilts, a hole tears or the spool snags. Lower the box before adjusting the spool. Keep hands away from the spool while it moves. Keep string and small parts away from toddlers and put them away after use. An adult stays at the table and keeps the string away from necks. [Health Canada toy safety guidance](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

## 💡 Background

The fixed end in B stops one end from paying out. As the spool rises, each vertical leg shortens by the amount that the box rises. The moving hand takes up both lengths. The result concerns distance and assumes a taut line. The family activity does not measure effort. [University of Wisconsin–Madison pulley demonstration](https://www.physics.wisc.edu/ingersollmuseum/exhibits/mechanics/pulleys/) · [RMIT pulley constraints](https://learninglab.rmit.edu.au/physics/advanced-dynamics-statics/blocks-pulleys/)

## 🔬 Checked science

- With two strands holding the box, each strand carries half the weight.[^1] The source counts supporting ropes for the ideal case. Real strings, a spool with friction and the weight of the box and spool make the share uneven. The card measures distance, not force.
- Raising the box by 5 cm means pulling about 10 cm of string with two strands.[^2] N is the number of supporting ropes, so 2 here. It holds for a taut string with no stretch.
- Pulley systems are part of crane hooks.[^3] The source says cranes use pulley systems. It does not name the hook block, so the card's "crane hook" is a small step beyond it.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Block and tackle* and revise the trial instructions.
- **v1.1** — Replace the hand-rise measurement with a flag on the string, and add checked-science sources.
- **v1.0** — Introduce *Block and tackle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "Of all simple machines, mechanical advantage is easiest to calculate for pulleys. Simply count the number of ropes supporting the load." Fetched 2026-12-15.

[^2]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "To raise a load 1 meter with a pulley system you have to pull N meters of rope." Fetched 2026-12-15.

[^3]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "Pulley systems are often used to raise flags and window blinds and are part of the mechanism of construction cranes." Fetched 2026-12-15.
