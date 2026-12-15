# 🏢 Earthquake shake table

Which tip sways farther relative to its foot when two different heights share one ground motion? The [vibration isolation](../vibration-isolation/README.md) activity compares supports under a single box. Here the two folded towers share a moving board.

## 🧪 Family trial

Use one uncreased section of thin carton for both strips. Fold each 3 cm foot to a right angle. Tape both sides of each foot to the board with equal lengths of tape, about 12 cm apart, toes pointing in the same direction. If a tower leans before the test, square up the fold.

On a smooth, level indoor floor, use a short strip of masking tape on one side edge of the board as a pointer. Put two aligned tape marks beside it on the floor, 4 cm apart in the direction perpendicular to the broad faces of the towers. Gently move the board back and forth between the marks five times. Look across the faces from the side to see each tip's sway relative to its foot. Record the shorter tower, the taller tower or a tie. Wait until both tips stop and repeat twice with the same stroke and pace. Stop if the board snags or a foot comes loose. An adult cuts the strips and can slide the board while the child observes.

Ages 7–12 and 20 minutes are estimates. Allow under CZK 50 for tape and reclaimed cardboard. Assume borrowed scissors, ruler and pencil. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/earthquake_table.py) checks 9 and 18 cm heights above a 30 × 20 cm board, three-centimetre feet, a 12 cm centre spacing and a 4 cm travel between tape marks. Both feet fit on the board and both marks stay beyond its travel path. The folded card and tape are idealised at the joint. The tips can respond differently at different rates, so the model makes no prediction about the winner of any particular test. Floor friction, tape adhesion, tip motion, print and child trials remain unverified.

## 📚 Sources

- [TeachEngineering, Testing the Effects of an Earthquake on the Structural Integrity of a Building](https://www.teachengineering.org/activities/nds-2787-earthquake-effects-structural-integrity-building) demonstrates a moving platform and different structural responses. This setup substitutes a hand-slid cardboard board and two strips of different lengths.
- [Seismological Society of America, EduQuakes](https://www.seismosoc.org/Publications/SRL/SRL_78/srl_78-3_eq.html) describes classroom shake tables and calibrated reproduction of earthquake ground motion. The hand-driven activity allows a qualitative comparison of two towers.
- [Acresfield Primary School, Design and Technology Risk Assessment](https://www.acresfield.cheshire.sch.uk/wp-content/uploads/2023/01/DT-Risk-Assessment-June-2023.pdf#page=7) covers hazards from cutting tools. An adult does the cutting in this activity.

## 🔬 Checked science

- An object tends to keep its state of motion, so a tower top lags when the base moves.[^1]
- In a real earthquake record the top of a tall building moved farther than its base: on the 49th floor it was five times the basement movement.[^2] That is one building and one quake, so the card claims no winner for a hand-driven board.

## 📝 Changelog

- **v1.1** — Add checked-science sources on inertia and building sway; clarify the reason sentence.
- **v1.0** — Introduce *Earthquake shake table* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Newton's Laws of Motion, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/>. "This tendency to resist changes in a state of motion is inertia" Fetched 2026-12-15.

[^2]: Shaking in an Irregular Structure, Fact Sheet 068-03, U.S. Geological Survey. <https://pubs.usgs.gov/fs/2003/fs068-03/irr.html>. "the horizontal displacement on the 49th floor of the building was five times" Fetched 2026-12-15.
