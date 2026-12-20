# 🏢 Earthquake shake table

Which tip sways farther relative to its foot when two different heights share one ground motion? The [vibration isolation](../vibration-isolation/README.md) activity compares supports under a single box. Here the two folded towers share a moving board.

## 🧪 Family trial

Use one uncreased section of thin carton for both strips. Fold each 3 cm foot to a right angle. Tape both sides of each foot to the board with equal lengths of tape, about 12 cm apart, toes pointing in the same direction. If a tower leans before the test, square up the fold.

On a smooth, level indoor floor, use a short strip of masking tape on one side edge of the board as a pointer. Put two aligned tape marks beside it on the floor, 4 cm apart in the direction perpendicular to the broad faces of the towers. Gently move the board back and forth between the marks five times. Look across the faces from the side to see each tip's sway relative to its foot. Record the shorter tower, the taller tower or a tie. Wait until both tips stop and repeat twice with the same stroke and pace. Stop if the board snags or a foot comes loose. An adult cuts the strips and can slide the board while the child observes.

Ages 7–12 and 20 minutes are estimates. Allow under CZK 50 for tape and reclaimed cardboard. Assume borrowed scissors, ruler and pencil. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/earthquake_table.py) checks 9 and 18 cm heights above a 30 × 20 cm board, three-centimetre feet, a 12 cm centre spacing and a 4 cm travel between tape marks. Both feet fit on the board and both marks stay beyond its travel path. The folded card and tape are idealised at the joint. The tips can respond differently at different rates, so the model makes no prediction about the winner of any particular test. Floor friction, tape adhesion, tip motion, print and child trials remain unverified.

## 🧻 Toilet-roll towers

The optional *Věže z ruliček* (*Toilet-roll towers*) page replaces card steps 1–2. Reuse the board and the marks from card step 3. Record lost storeys in picture 5 instead of recording sway in the card table. An adult cuts the 16 × 3 cm marking band and nine 6 × 6 cm floors from a cereal box. The 5 × 5 cm square checks print scale. Every pair of scissors has an adult symbol and the hint warns about sharp edges.

- Pictures 1–2 show three matching 10 cm rolls, 4–5 cm across. Wrap the same band round each roll and mark three successive 3 cm lengths. An adult cuts along the lines to make nine rings.
- Picture 3 shows the bottom rings 12 cm apart, centre to centre. The plan and section show two 20 × 25 mm tape tabs per ring, one at the front and one at the back. Press each tab up the outside wall and onto the board.
- Picture 4 shows the reset. Centre a loose square on each ring, then alternate rings and squares for three and six storeys, ending with a square. Tape only the bottom rings.
- Picture 5 shows the board pointer, two floor marks and five 4 cm trips out and back. Both towers ride together. Repeat at a faster pace each round until a tower loses a storey. Tick its column, restore both stacks as in picture 4 and restart at the original pace. Use one row per trial for three trials. The speed needed to dislodge a storey is untested.

The [model](scripts/earthquake_table.py) builds the ring towers on the same board, measures them for the narrowest and widest roll and hides them from the opening render.

| Check                                            | Roll 4 cm across | Roll 5 cm across |
| ------------------------------------------------ | ---------------- | ---------------- |
| Short / tall stack height, rings and floors (cm) | 9.135 / 18.270   | 9.135 / 18.270   |
| Short / tall height to floor width (ratio)       | 1.52 / 3.04      | 1.52 / 3.04      |
| Card rim round each ring (cm)                    | 1.00             | 0.50             |
| Marking band overlap after one turn (cm)         | 3.43             | 0.29             |

Each 10 cm roll gives three 3 cm rings, so three rolls make both towers. The rings alone stack to 9 and 18 cm, the card tower heights. The floors are 6 cm apart, and every ring, floor and tape tab stays on the board. Each 2 cm tape piece lies 1.5 cm on the board and rises 1 cm up the ring, below the first floor.

The 10 cm roll length and the 4–5 cm diameter are design assumptions, not measurements of local rolls. A roll shorter than 9 cm gives fewer rings, and one wider than 5 cm leaves less card round the ring and less band overlap. The model makes no prediction about which storey slides, when a tower tips or which tower wins. The tall tower is higher than the 12 cm spacing, so if it tips sideways instead of along the stroke it can reach the short one. Egg-carton storeys are left out because cups differ between cartons and the supply symbols have no egg carton. Rolls and a cereal box are reused, so the extra cost stays within the tape estimate above. Print, physical, picture-sequence and child trials of the page are pending.

## 📚 Sources

- [TeachEngineering, Testing the Effects of an Earthquake on the Structural Integrity of a Building](https://www.teachengineering.org/activities/nds-2787-earthquake-effects-structural-integrity-building) demonstrates a moving platform and different structural responses. This setup substitutes a hand-slid cardboard board and two strips of different lengths.
- [UC San Diego’s shake table](https://today.ucsd.edu/story/we-are-safer-during-and-after-earthquakes-thanks-to-uc-san-diegos-shake-table) reproduces ground motion from past earthquakes.[^3] The hand-driven board allows only a qualitative comparison of two towers.
- An adult does the cutting in this activity.

## 🔬 Checked science

- An object tends to keep its state of motion, so a tower top lags when the base moves.[^1]
- In a real earthquake record the top of a tall building moved farther than its base: on the 49th floor it was five times the basement movement.[^2] That is one building and one quake, so the card claims no winner for a hand-driven board.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Earthquake shake table* and revise the trial instructions.
- **v2.0** — Cite UC San Diego’s shake table as the full-scale example.
- **v2.0** — Add an optional household-parts build, *Toilet-roll towers*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources on inertia and building sway; clarify the reason sentence.
- **v1.0** — Introduce *Earthquake shake table* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: We Are Safer During and After Earthquakes Thanks to UC San Diego’s Shake Table, UC San Diego. <https://today.ucsd.edu/story/we-are-safer-during-and-after-earthquakes-thanks-to-uc-san-diegos-shake-table>. “Researchers program the table to move in ways that recreate actual ground motions that have occurred during past earthquakes” Fetched 2026-12-20.

[^1]: University Physics Volume 1, §5.2 Newton’s First Law, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law>. “inertia, the ability of an object to resist changes in its motion” Fetched 2026-12-20.

[^2]: Shaking in an Irregular Structure, Fact Sheet 068-03, U.S. Geological Survey. <https://pubs.usgs.gov/fs/2003/fs068-03/irr.html>. "the horizontal displacement on the 49th floor of the building was five times" Fetched 2026-12-15.
