# 🏢 Earthquake shake table

Which tip sways farther relative to its foot when two different heights share one ground motion? The [vibration isolation](../vibration-isolation/README.md) activity compares supports under a single box. Here the two folded towers share a moving board.

## 🧪 Family trial

An adult cuts the 30 × 20 cm board in advance and makes two single knife cuts in it, each 3.5 cm long, on the line half-way between the longer edges, 12 cm apart centre to centre. Make each slit one cut without removing a sliver, so the card grips the strip. The child does the rest. Mark two strips, 3 × 21 cm and 3 × 12 cm, on one uncreased 6 × 21 cm piece of thin carton with a shared fold line 3 cm from one end. Cut them out and draw a storey every 3 cm from the fold line, a door in the first and windows in the others. The shorter tower has three storeys, the taller six. Fold each foot to a right angle along a ruler. Push each strip up through its slit from below until the foot rests against the board, with both feet pointing to the same long edge, so both cards bend in the direction of travel. Stand the board on its long edge and tape over the whole of each foot. If a tower leans, square up the fold, press the foot to the board and tape it again.

Work on a smooth, level indoor floor. Sit by the shorter edge near the shorter tower. Lay one heavy book flat against the longer edge on the left and another flat on the right, 4 cm from the board. The books set the same travel for every slide and every pace. Hold the shorter edge with both hands, so no finger is between board and book, and slide the board from book to book, five times back and forth. Watch how far each tip swings from the spot above its foot. Record taller, shorter or the same, wait until both stop and change only the pace.

| Pace  | Cue for each slide                      |
| ----- | --------------------------------------- |
| Slow  | Say “twenty-one”                        |
| Brisk | Say “two”                               |
| Fast  | As fast as possible, the books stay put |

The slow pace may show almost no sway in either tower. That is a result too. Repeat a pace when the answer is unclear. Stop if the board snags. If a book moves, lay another on top and measure the gap again. The books lie flat and the towers are light card, so nothing heavy can tip. In the challenges a coin taped to the shorter tip changes its mass and a 13 cm tower from a 3 × 16 cm strip takes the slit of the shorter one. The 6 × 21 cm piece leaves only 3 × 9 cm, so the supplies list a cereal box for improving. It also gives the nine floors of the roll towers. Neither result is claimed. Keep the coin away from small children.

Ages 7–12 and 35–65 minutes for the card towers, the adult’s cutting included, are estimates. The toilet-roll towers take extra time. A child aged 7 can cut and fold cereal carton with ordinary scissors, so the only adult jobs are the stiff board with its slits and the toilet rolls. Cut on a cutting board and put the knife away before the child starts. Allow under CZK 50 for tape and reclaimed cardboard. Assume borrowed scissors, ruler, pencil and coin. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/earthquake_table.py) checks 9 and 18 cm towers measured from their feet, a 30 × 20 cm board, three-centimetre feet under it, a 12 cm centre spacing and a 4 cm travel between two books. Above the board stand 8.55 and 17.55 cm. The slits are 5 mm longer than the strips are wide. Both feet and their tape stay under the board and the books are 2 cm thick against 4 mm of board. The folded card and tape are idealised at the joint. The tips can respond differently at different rates, so the model makes no prediction about the winner of any particular test. Floor friction, the grip of the slits, tape adhesion, the books as stops, tip motion, print and child trials remain unverified.

## 🧻 Toilet-roll towers

The optional *Věže z ruliček* (*Toilet-roll towers*) page replaces card steps 1–2. Peel off the tape, pull the card towers out and reuse the board and the books from card step 3. The rings cover the slits. Record lost storeys in picture 5 instead of recording sway in the card table. The child cuts the 16 × 3 cm marking band and the 6 × 6 cm square from the sheet, then traces the square nine times onto a cereal box and cuts out the floors. An adult cuts the rolls. The 5 × 5 cm square checks print scale. The band keeps its 3 cm width because it sets the ring height, and the floors keep 6 cm so that the two towers stay 6 cm apart.

- Picture 1 shows one of three matching 10 cm rolls, 4–5 cm across. Wrap the band round the bottom and draw along its upper edge. Move it up twice.
- Picture 2 shows the adult cutting along the lines to make nine rings.
- Picture 3 shows the bottom rings 12 cm apart, centre to centre. Tape each ring to the board at the front and at the back.
- Picture 4 shows the reset. Lay a loose square on each ring, then alternate rings and squares for three and six storeys, ending with a square. Tape only the bottom rings.
- Picture 5 shows the two books and five 4 cm trips back and forth. Repeat at a faster pace until a tower loses a storey. Tick its column, restore both stacks and restart at the slow pace. Use one row per trial. The speed needed to dislodge a storey is untested. The bump against a book may drop a loose storey even at a slow pace.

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

## 🔬 Checked science

- An object tends to keep its state of motion, so a tower top lags when the base moves.[^1]
- In a real earthquake record the top of a tall building moved farther than its base: on the 49th floor it was five times the basement movement.[^2] That is one building and one quake, so the card claims no winner for a hand-driven board.
- The free end of a longer strip moves farther under the same push, so longer card bends more easily.[^4] The source loads a wooden beam. Here the card's own lag does the pushing.

## 📝 Changelog

- **v5.0** — Rebuild *Earthquake shake table*. Push the towers up through slits and tape their feet under the board, draw storeys on them and slide the board between two books. Set the time to 35–65 minutes.
- **v4.0** — Add a simpler start and a link to *Foundation on sand*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Earthquake shake table* and revise the trial instructions.
- **v2.0** — Cite UC San Diego’s shake table as the full-scale example.
- **v2.0** — Add an optional household-parts build, *Toilet-roll towers*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources on inertia and building sway; clarify the reason sentence.
- **v1.0** — Introduce *Earthquake shake table* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: We Are Safer During and After Earthquakes Thanks to UC San Diego’s Shake Table, UC San Diego. <https://today.ucsd.edu/story/we-are-safer-during-and-after-earthquakes-thanks-to-uc-san-diegos-shake-table>. “Researchers program the table to move in ways that recreate actual ground motions that have occurred during past earthquakes” Fetched 2026-12-20.

[^1]: University Physics Volume 1, §5.2 Newton’s First Law, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law>. “inertia, the ability of an object to resist changes in its motion” Fetched 2026-12-23.

[^2]: Shaking in an Irregular Structure, Fact Sheet 068-03, U.S. Geological Survey. <https://pubs.usgs.gov/fs/2003/fs068-03/irr.html>. "the horizontal displacement on the 49th floor of the building was five times" Fetched 2026-12-15.

[^4]: Bending wood beams, demonstration 32.30, Department of Physics, University of California Santa Barbara. <https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/32.30.html>. "the displacement at the end of the cantilever increases as the cube of its length" Fetched 2026-12-23.
