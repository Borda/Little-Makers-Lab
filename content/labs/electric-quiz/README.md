# ❓ Electric quiz

Build a matching board with hidden links rather than a fixed quiz topic. For example, draw three shapes on the left and their names in mixed order on the right. The sample layout matches question 1 to answer B, 2 to C and 3 to A. Test one question against each of the three answers before trying the other questions. Keep the first contact, lamp, source and leads fixed. Repeat the correct pair once if any observation is unclear.

## 🧪 Family trial

Use a dry indoor table. In the paper version, mark 1–3 and A–C on the face. Mark the same points as seen from the reverse, then draw the matching links on that side. Trace the rear joins to check each guess. Where two lines cross, give one a small hump so the links stay distinct. Draw the lamp circuit on the face. The paper route checks the board's logic.

For a live version, an adult makes the six holes, fits and folds the split pins, and attaches one insulated clip lead per pair on the rear. Keep metal pins and exposed clip ends apart. Place the board on two reused card supports if resting on the rear clips would bring them together. On the front use the remaining three leads to make the illustrated tester loop. One fitted insulated clip goes from the protected source to the lamp. The two testing leads run from the free lamp terminal and the free source terminal to opposite columns. Keep the 1.5 V incandescent bulb in the circuit at all times. Follow the kit manual and use its rated fused one-AA holder. The adult operates the complete setup and inserts one intact 1.5 V AA only briefly after checking each pair. The adult removes the cell before moving either clip, never links the poles directly and never uses mains. Stop at heating or damage. If all trials stay dark, check the unpowered circuit and contacts before drawing a conclusion.

Allow about 30 minutes. Use scrap card and a pencil and borrow all electronics. CZK 0 is possible with reused materials. Allow roughly CZK 20 for an optional compatible cell and CZK 15 for a few split pins. These are planning estimates, with no new purchase required.

## 📐 Model

The [assembly](scripts/electric_quiz.py) models the [board dimensions](dimensions.yaml) in centimetres. The two columns sit 6.40 cm apart and each row is 3.00 cm from the next. Six split-pin heads seat on 0.21 cm card with separate exposed terminals underneath. The model checks a 5.00 × 1.44 cm representative AA, board edge clearances and the gap between adjacent rear contacts. Insulated rear leads can cross without joining in the diagram. The saved pose illustrates a possible match. Electrical continuity, physical build, print and family trials remain pending.

## 📚 Sources

- [MIT Edgerton Center](https://edgerton-dev.mit.edu/k-12-education/classroom-visits/topics/electrical-engineering/quizboards) uses quizboards to explore open and closed circuits. This design gives three child-chosen pairs, a paper option and a classroom bulb kit with fitted leads.
- [California Department of Education electrical safety](https://www.cde.ca.gov/ci/pl/electricalsafety.asp) identifies short circuits, heat and damaged insulation as risks. It calls for dry surfaces, classroom-rated equipment and disconnected power during adjustments. [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) supplies representative AA dimensions.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for rounded electrical contacts, insulated leads and single-axis mesh measurements.
- **v1.0** — Introduce *Electric quiz* with Czech and English instructions, printable illustrations and a 3D assembly model.
