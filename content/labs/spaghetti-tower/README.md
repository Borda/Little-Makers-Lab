# 🍝 Spaghetti tower

How many coins can a spaghetti tripod carry? The child changes the distance between the feet and loads the top of the tower until it falls. The separate triangle brace activity tests whether a frame can change shape under a sideways push.

## 🧪 Family trial

Use a level indoor table. For each trial, set out three clay balls with all three centre distances equal. Try 10, 20 and 30 cm in turn. Use three new straight, dry 25 cm strands, four soft balls 2 cm across and the same bottle cap each time. Press the cap onto the top ball with its open side up. Press the feet lightly onto the table. Have an adult steady the strands while the child fits their ends near the centres of the balls. Re-form the clay between trials.

Record a guess in coins before loading the tower. Both builders let go and count to five at the same pace each time. Then add the same coins one at a time, gently and with the face to the side, until the tower falls or 20 coins are on the cap. Record the number of coins at the fall, or 20+. The optional fourth spacing is 15 cm. The coin count is a planning choice: the loads that these towers carry are not yet measured, so adjust the coin number after a first family trial.

The [Royal Institution’s spaghetti tower](https://www.rigb.org/learning/activities-and-resources/spaghetti-towers) uses marshmallow joints. Here reusable clay and a fixed number of legs let the child study slope. Follow the [eye precautions](https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf#page=3). Keep the ends away from faces and avoid bending or snapping the strands. Stop if a strand cracks and have the adult collect the pieces. Follow [Health Canada’s craft advice](https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/consumer-education/your-child-safe/play-time.html) on supervision, clay made for children, keeping materials out of mouths and washing hands.

Allow an estimated 30 minutes for ages 7–12 with an adult. Plan CZK 5–30 for the portions used, less with leftover clay. Borrow a pencil and ruler or budget about CZK 10 and CZK 50 respectively. These are planning estimates, with no purchase or local price check.

## 📐 Geometry

The [model](scripts/spaghetti_tower.py) uses the [dimensions in centimetres](dimensions.yaml). The strand length stays fixed. As the feet move out, the horizontal part of each leg’s reach grows. By Pythagoras the vertical rise must decrease. For spacing s the distance from the triangle centre to a foot is s/√3. The top tips sit 0.2 cm out from the centre to avoid collisions. Each leg rises by √(25² − (s/√3 − 0.2)²) cm, plus 0.88 cm below its lower end and 1 cm above its upper end for total height.

`make model spaghetti-tower` checked the three foot distances, table contact, strand lengths and ends inside the clay. Measured mesh heights were 26.25 cm at 10 cm, 24.16 cm at 20 cm and 20.10 cm at 30 cm. The 15 cm challenge gave 25.40 cm. The opening shows the widest arrangement. The static model cannot establish whether the clay holds, how far the pasta bends or whether a child can complete the test. The model shows the unloaded tower only. Print and family trials, including the coin loads, are pending.

## 🔬 Checked science

- A slender strand under a squeezing load can suddenly bend sideways (buckle) once the load passes a critical value, so a leg can buckle before the clay lets go.[^1]
- In a symmetric tripod with a centred load, each ideal compression leg carries one third of the vertical load. The force runs along the leg.[^4] The outward push is that vertical share times the tangent of the leg’s angle from vertical, so it increases as the leg slants. This model assumes straight legs, friction holding the feet and loading at the ends. Actual strand deflection and failure still require a physical trial.
- Spaghetti can poke eyes and its snapped fragments can fly into them, so keep the ends and pieces away from faces.[^2]
- Use only modelling clay made for children, and have children wash their hands after the task (page opened through WebFetch only, since the host rejects scripted downloads).[^3]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Spaghetti tower* and revise the trial instructions.
- Explain outward thrust in the ideal tripod model.
- **v2.0** — Replace the height test with a coin-loading test of how much each tripod holds.
- **v1.0** — Introduce *Spaghetti tower* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Chapter 15: Columns, Engineering LibreTexts (Strength of Materials). <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/15:_Columns>. "When the compressive load reaches a critical point, columns may undergo sudden sideways deflection, a phenomenon known as buckling." Fetched 2026-12-15.

[^4]: Statics, lecture 22, Two-force members, p. 264, Purdue University. <https://www.purdue.edu/freeform/statics/wp-content/uploads/sites/13/2019/10/Lecture_22_Filled.pdf#page=3>. "The forces acting on the member must be collinear and act along the line connecting the two points C and D" Fetched 2026-12-16.

[^2]: Spaghetti towers, Royal Institution. <https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf>. "avoid poking it into a body part, especially the eyes, and be careful to avoid shooting fragments into eyes when snapping it." Fetched 2026-12-15.

[^3]: Play time (Your Child Safe), Health Canada. <https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/consumer-education/your-child-safe/play-time.html>. "Only use modelling clay made for children" Fetched 2026-12-15.
