# 🥚 Package for a clay egg

Ages 7–12, about 25 minutes. An adult only cuts the cloth and the bubble wrap. Which of three packages (paper, cloth or bubble wrap) leaves the smallest flat spot on a 3 cm clay egg dropped from table height? The child wraps three equal eggs, drops each one on a board beside the table edge, unwraps it and measures the flat spot with a ruler. Then the child shows a friend the three eggs side by side and says which package took the hit. The [paper shock absorber](../paper-damper/README.md) squashes a folded strip under a block. Here the child makes a package and reads the effect on the thing inside it. A [seat belt for Teddy](../teddy-seat-belt/README.md) stops a passenger by holding it. The package slows the egg over a longer distance.

## 🧪 Family trial

Use a hard floor beside a table. Provide 3 clay eggs 3 cm wide (about 20 g each), one 15 × 15 cm square each of cloth (a T-shirt or tea towel), paper and bubble wrap, five 6 cm strips of tape (three for the test and one for each challenge), a wooden board or other hard mat, a 30 cm ruler, a pencil and scissors.

1. Roll three balls of clay, each 3 cm wide against the ruler. Use clay at room temperature and keep every egg the same size.
2. The child draws and cuts a 15 × 15 cm paper square. An adult uses it as a pattern for the cloth and the bubble wrap. Put an egg in the middle of a square, lift the four corners above it, pull them into a stalk and tape the stalk with one 6 cm strip.
3. Lay the board on the floor against the table edge and keep feet away. Hold a package by its stalk over the board with its bottom level with the table top, let go and do not push. The drop is 73.5 cm in the model.
4. Unwrap the egg without squeezing it and turn it to find the flat spot. Put the zero of the ruler at one edge of the spot and read the other edge in mm. Line the three eggs up for a friend.
5. To repeat, roll each egg back to 3 cm, wrap it again with a new strip of tape and drop it from the same place.

Predict before every drop. The repeat shows how much two drops of the same package differ. A package that opens, a push when letting go or a soft, warm egg changes the result. Whether a flat spot is large enough to read in mm needs a physical trial.

**Why it works.** Every package stops the egg by pushing on it for a short time. A package that squashes makes the stop last longer, so the same change in speed needs a smaller push. Hewitt explains this as impulse and padding in the chapter on momentum in *Conceptual Physics*. The card gives the cause and leaves the result to the child. Which package squashes most is for the trial to show.

**Safety.** Plasticine and plastic film are small parts or a choking and suffocation risk for children under three. The card says so in the adult box. Keep feet off the landing board and drop only beside the table, never over a head. An adult cuts the cloth and bubble wrap.

**Estimated budget.** Allow about CZK 40 for plasticine and tape. Bubble wrap, cloth, paper, board, ruler and scissors are reused. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/clay_egg_package.py) reads [centimetres](dimensions.yaml). Running `make model clay-egg-package` printed these measurements.

| Package | Outer width (cm) | Wrap thickness (cm) | Egg width (cm) |
| ------- | ---------------- | ------------------- | -------------- |
| Paper   | 3.02             | 0.01                | 3.00           |
| Cloth   | 3.10             | 0.05                | 3.00           |
| Bubbles | 3.80             | 0.40                | 3.00           |

A 15 cm square reaches 10.6 cm from the middle to a corner. The egg needs 6.7 cm, which is half its circumference plus a 2 cm overlap. Round the egg the wrap uses 4.7 cm, so the corners stand 5.9 cm and the sides 2.8 cm above it as a tuft. The 6 cm tape strip is longer than the 4.8 cm needed to go round a 0.6 cm stalk. The model puts the 30 × 20 cm board against the table edge. It holds 21.8 cm of packages in a row and the drop from table top to board is 73.5 cm.

The checks establish static fit. The thickness of the cloth and bubble wrap is a design choice, not a measurement. Impact, squashing, the size of the flat spot, the result and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- Stopping over a longer time needs a smaller force.[^1] The textbook example compares stops of 2.5 s and 0.20 s. The card says that the egg "takes longer to stop". The squashing time is not measured here.
- A car airbag works on the same principle.[^2]
- Clay and plastic film are not for children under three because of choking and suffocation: unable to verify. The consumer safety page opened gave only a fragment about products for children under 3 that present a choking hazard, so no quote is recorded. The adult warning stays on the card.

## 📝 Changelog

- **v3.1** — Clarify the supplies, the challenges and the troubleshooting. Correct the English wording of the table and the adult help.
- **v3.0** — Add a simpler start and a link to *Paper shock absorber*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Package for a clay egg* and revise the trial instructions.
- **v1.0** — Introduce *Package for a clay egg* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, section 9.2 Impulse and Collisions, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions>. "The airbag and seatbelt slow his velocity, such that he comes to a stop in approximately 2.5 s." Fetched 2026-12-15.

[^2]: University Physics Volume 1, section 9.2 Impulse and Collisions, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions>. "You see that the value of an airbag is how greatly it reduces the force on the vehicle occupants." Fetched 2026-12-15.
