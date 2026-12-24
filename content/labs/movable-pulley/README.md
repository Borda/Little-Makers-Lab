# 🧵 Block and tackle

Compare the hand travel needed to raise the same light cardboard box by 5 cm. The empty spool travels with the box. In A the string attaches directly to the spool. In B it loops underneath the spool, with one end stationary. The existing [laundry pulley](../laundry-pulley/) compares the direction of travel and the [well winch](../well-winch/) counts crank turns.

## 🧪 Family trial

1. Mark the centres of two opposite walls 1 cm below the rim. An adult pierces them with an awl and widens them until a blunt round pencil turns freely.
2. Hold the spool in the box and push the pencil through the first hole, the spool and the second hole. A spare smooth dowel with rounded ends can replace the pencil if it passes through the spool with room to turn.
3. Stand a 30 cm ruler with its zero on the table and tape it to a tall box. Tape a strip at 5 cm. This floor strip shows where to stop.
4. For A thread the string under the spool and tie it on top, midway between the rims. Pull it taut while the box still stands. Tape a flag onto the string beside the 10 cm mark. Predict, then pull straight up until the base is level with the floor strip. Read the flag and subtract 10.
5. For B lower the box, take off the flag, undo the knot and pass the string under the spool. The adult holds one end still about 16 cm above the table, so the hand clears the raised spool. Tape a new flag beside 10 cm on the other end, predict and pull as in A. Repeat B.
6. Keep the box, spool, ruler, rise and starting flag height the same. Compare all three readings with the predictions. The child then chooses a smaller lift, and an older child looks for the rule at 2, 3 and 4 cm.

## 📐 Geometry

The [model](scripts/movable_pulley.py) reads centimetres from [dimensions.yaml](dimensions.yaml). The 0.70 cm pencil has 0.075 cm nominal radial clearance in the card holes and 0.08 cm at the spool bore. A 3 cm spool in the 8 cm box has 2.32 cm clearance to either inside wall. In the ideal geometry, a 5 cm rise takes 5 cm of grip travel in A and 10 cm in B. The model checks the remaining straight strands at the 5 cm target and along the full stroke. Grip levels are illustrative. Spool slip, mounting strength and the family build and print trials are pending.

## 🧰 Supplies and safety

Reuse a small open box, an empty spool and a blunt pencil. Allow an estimated CZK 0–10 for the consumed string and tape. Borrow a ruler. These figures assume household stock. Stop if the box tilts, a hole tears or the spool snags. Lower the box before adjusting the spool. An adult does the piercing and puts the awl away. Keep hands away from the spool while it moves. Keep string and small parts away from toddlers and put them away after use. An adult stays at the table and keeps the string away from necks. [Health Canada toy safety guidance](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html)

## 💡 Background

The fixed end in B stops one end from paying out. As the spool rises, each vertical leg shortens by the amount that the box rises. The moving hand takes up both lengths. The result concerns distance and assumes a taut line. The family activity does not measure effort. [University of Wisconsin–Madison pulley demonstration](https://www.physics.wisc.edu/ingersollmuseum/exhibits/mechanics/pulleys/) · [RMIT pulley constraints](https://learninglab.rmit.edu.au/physics/advanced-dynamics-statics/blocks-pulleys/)

## 🔬 Checked science

- With two strands holding the box, each strand carries half the weight.[^1] The source counts supporting ropes for the ideal case. Real strings, a spool with friction and the weight of the box and spool make the share uneven. The card measures distance, not force.
- Raising the box by 5 cm means pulling about 10 cm of string with two strands.[^2] N is the number of supporting ropes, so 2 here. It holds for a taut string with no stretch.
- Pulley systems are part of crane hooks.[^3] The source says cranes use pulley systems. It does not name the hook block, so the card says only that cranes have pulleys.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Well winch*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Block and tackle* and revise the trial instructions.
- **v1.1** — Replace the hand-rise measurement with a flag on the string, and add checked-science sources.
- **v1.0** — Introduce *Block and tackle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "Of all simple machines, mechanical advantage is easiest to calculate for pulleys. Simply count the number of ropes supporting the load." Fetched 2026-12-15.

[^2]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "To raise a load 1 meter with a pulley system you have to pull N meters of rope." Fetched 2026-12-15.

[^3]: 9.3 Simple Machines, Physics, OpenStax. <https://openstax.org/books/physics/pages/9-3-simple-machines>. "Pulley systems are often used to raise flags and window blinds and are part of the mechanism of construction cranes." Fetched 2026-12-15.
