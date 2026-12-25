# 📦 Loading ramp

How many coins does it take to start the same toy car up a short, a middle and a long ramp? All three ramps rise to the same 6 cm stack of books. A string runs from the car over the books to a paper cup beside the table. The child drops coins into the cup one at a time until the car sets off by itself.

## 📏 Family trial

Use an indoor table with an open edge. An adult cuts three strips of stiff packing cardboard 10 cm wide and 22, 32 and 42 cm long. Fold up the last 2 cm of each, so that 20, 30 and 40 cm remain between the foot and the fold. Line the books up with the table edge. Turn them so that they take up at most 15 cm between the ramp and the edge.

1. Tape the fold of the shortest ramp onto the top book. The other end rests on the table. Steady the ramp at the books.
2. Tape one end of a 75 cm string to the front of the car, clear of the wheels. An adult makes two holes under the rim of the cup and the child ties the other end through them. Lead the string up the middle of the ramp and over the books. The cup hangs beside the table with its rim below the table top.
3. Choose what the car carries and keep that load for all three ramps. Guess the number of coins. Set the back of the car at the foot, then add matching coins one at a time and wait a moment after each.
4. An adult catches the car at the top. Record the coins, empty the cup and reset. Repeat with the next ramp. Record a tie if two ramps need the same number.

If 20 coins do not move the car, take off some of its load and start all three ramps again. If one coin is enough on every ramp, add load. Several light coins separate the ramps better than a few heavy ones.

**Why coins replaced the rubber band.** The earlier version slid a light box and read the stretch of a rubber band. By calculation with a friction coefficient of 0.45, the pull on the box fell by only about 18% between the 20 cm and 40 cm ramps, so the family could easily see no difference. A rolling car loses much less to friction. The string still rubs on the fold and the books by a similar share on every ramp. These are estimates, not measurements.

## 🛟 Preparation

Put a cushion under the cup. Keep fingers away from the falling cup. Coins and string stay away from babies and toddlers. Use a car that rolls freely when nudged. Allow about 30 minutes for ages 7–12 with an adult. A younger child can call out when the car moves. Reuse packaging, string and a paper cup and borrow the car, coins, books, ruler and scissors. The planning estimate for tape and household stock is CZK 0–10. No purchase or family trial has been recorded.

## 📐 Geometry

Running `make model loading-ramp` checked the [Blender meshes](scripts/loading_ramp.py) against the [centimetre dimensions](dimensions.yaml). All four wheels touch the ramp. Each fold meets the near top edge of the 6.00 cm stack.

| Ramp (cm) | Cup rim below the table top at the start (cm) | Lowest point of the cup when the car is at the top (cm) |
| --------- | --------------------------------------------- | ------------------------------------------------------- |
| 20        | 29.00                                         | 46.40                                                   |
| 30        | 19.00                                         | 46.40                                                   |
| 40        | 9.00                                          | 46.40                                                   |

The model keeps 60 cm of free string and hides 4 cm under tape and knots. The family cuts 75 cm to have enough for both. The modelled books are 13 cm deep from ramp to edge. By calculation, books 15 cm deep raise the cup by 2 cm, so on the 40 cm ramp its rim still hangs 7 cm below the table top. Books 22 cm deep would lift the rim level with the table top. The model uses a table top 3 cm thick and a table 70 cm high. The saved pose shows the 40 cm ramp.

Rolling, string friction, coin counts and child usability still need a family trial.

## 🔬 Checked science

- Pushing a cart up a slope takes less force than lifting it straight up, so a longer, gentler ramp to the same height needs a weaker pull.[^1] The source compares a ramp with lifting. The step from “longer ramp” to “weaker pull” rests on the geometry of the ramp.
- Without friction, a ramp needs the same work as lifting straight up, so a weaker pull acts over a longer distance.[^2] The same comparison holds for each of the three ramps. Real wheels and string have friction, so the coin counts will not follow an exact ratio.
- The part of the weight that pulls the car down the ramp grows with the weight and with the steepness.[^3] So a heavier load needs more coins on the same ramp.
- A ramp helps people in wheelchairs reach a higher place without stairs.[^4]

## 📝 Changelog

- **v3.1** — Clarify the supplies and building step 2. Correct the English wording of the explanation, the challenges and steps 1 and 3.
- **v3.0** — Add a simpler start and a link to *Cone rolling uphill*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.1** — Clarify when to read the band length and reset the box between slopes.
- **v2.0** — Add family play and discovery tasks to *Loading ramp* and revise the trial heading.
- **v1.1** — Add checked-science sources and reword the ramp steps and the mark sequence.
- **v1.0** — Introduce *Loading ramp* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.5 Simple Machines, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-5-simple-machines>. "Pushing a cart up a plane is easier than lifting the same cart straight up to the top using a ladder" Fetched 2026-12-23.

[^2]: 9.5 Simple Machines, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-5-simple-machines>. "However, the work done in both cases (assuming the work done by friction is negligible) is the same." Fetched 2026-12-23.

[^3]: 4.5 Normal, Tension, and Other Examples of Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "The magnitude of the component of the weight parallel to the slope is w∥ = w sin (25º) = mg sin (25º)" Fetched 2026-12-23.

[^4]: Slide Right on by Using an Inclined Plane, TeachEngineering. <https://www.teachengineering.org/lessons/cub_simple_lesson04>. "ramps are inclined planes that make it easier for people in wheelchairs move to a higher location instead of using the stairs." Fetched 2026-12-23.
