# 🍝 Spaghetti tower

How high can a tripod stand on its own? The child changes the distance between the feet and measures the top of the tower. The separate triangle brace activity tests whether a frame can change shape under a sideways push.

## 🧪 Family trial

Use a level indoor table. For each trial, set out three clay balls with all three centre distances equal. Try 10, 20 and 30 cm in turn. Use the same three straight, dry 25 cm strands and four soft balls 2 cm across each time. Press the feet lightly onto the table. Have an adult steady the strands while the child fits their ends near the centres of the balls. Re-form the clay between trials.

Record a guess in centimetres before releasing the tower. Both builders let go and count to five at the same pace each time. Hold the ruler upright beside the tower, zero level with the table, without propping it up. Read the height to the top of the clay. Mark a fall with a cross and compare only standing towers. The optional fourth spacing is 15 cm.

The [Royal Institution’s spaghetti tower](https://www.rigb.org/learning/activities-and-resources/spaghetti-towers) uses marshmallow joints. Here reusable clay and a fixed number of legs let the child study slope. Follow the [eye precautions](https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf#page=3). Keep the ends away from faces and avoid bending or snapping the strands. Stop if a strand cracks and have the adult collect the pieces. Follow [Health Canada’s craft advice](https://www.canada.ca/en/health-canada/services/consumer-product-safety/reports-publications/consumer-education/your-child-safe/play-time.html) on supervision, clay made for children, keeping materials out of mouths and washing hands.

Allow an estimated 30 minutes for ages 7–12 with an adult. Plan CZK 5–30 for the portions used, less with leftover clay. Borrow a pencil and ruler or budget about CZK 10 and CZK 50 respectively. These are planning estimates, with no purchase or local price check.

## 📐 Geometry

The [model](scripts/spaghetti_tower.py) uses the [dimensions in centimetres](dimensions.yaml). The strand length stays fixed. As the feet move out, the horizontal part of each leg’s reach grows. By Pythagoras the vertical rise must decrease. For spacing s the distance from the triangle centre to a foot is s/√3. The top tips sit 0.2 cm out from the centre to avoid collisions. Each leg rises by √(25² − (s/√3 − 0.2)²) cm, plus 0.88 cm below its lower end and 1 cm above its upper end for total height.

`make model spaghetti-tower` checked the three foot distances, table contact, strand lengths and ends inside the clay. Measured mesh heights were 26.25 cm at 10 cm, 24.16 cm at 20 cm and 20.10 cm at 30 cm. The 15 cm challenge gave 25.40 cm. The opening shows the widest arrangement. The static model cannot establish whether the clay holds, how far the pasta bends or whether a child can complete the test. Print and family trials are pending.

## 📝 Changelog

- **v1.0** — Introduce *Spaghetti tower* with Czech and English instructions, printable illustrations and a 3D assembly model.
