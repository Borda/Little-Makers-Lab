# 📄 Paper fatigue

Compare the number of folds until the first visible split in three dry papers: ordinary printer paper, notebook paper and a single smooth wall of a paper bag. Unlike the [paper bridge](../paper-bridge/README.md), where the folds change the shape before loading, this trial tracks the effect of repeatedly bending the same crease.

## 🧪 Family trial

Work at a dry, well-lit table. Cut each 12 × 2 cm strip alongside an original sheet edge, away from creases, seams and glued layers. Draw a pencil dot on one face of each strip and mark predictions before folding. Bring the two short ends together, rub a finger along the crease and back once and reopen. Count that as one fold. Turn the strip over and fold in the opposite direction at the same crease, with the dot now outside. After every fold, reopen the strip, pull the ends gently and inspect the crease. The gentle pull opens a small split so that a child can see it. Use the same person, motion, pressure and pull for all three strips. Stop at the first visible split, including at a side edge, or after 40 folds. Record `>40` for a strip that reaches the limit intact. Keep the samples to look at the edge and crease together.

For comparison, TAPPI T 511 measures folding endurance by folding a paper strip back and forth under controlled tension.[^1] Here the child stops at a first visible split and applies pressure and a light pull by hand. Results describe the samples and the method used. Paper thickness, grain direction and pressure can all affect a comparison. The paper types vary as whole materials. The extension tests just the direction of the strip on the same sheet. For more on fold testing and directional properties, see [TAPPI T 511](https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t511-b-2-d-1-sarg.pdf).

A grown-up supervises cutting and helps if needed. Use child-sized round-tipped scissors and cut at the table. Stop using the scissors if they slip or snag, and ask the grown-up to cut that strip.

Estimated consumables are CZK 0–10 using offcuts and a reused bag. Borrow scissors, a ruler and a pencil from the household kit. Timing is a 25-minute planning estimate: about 7 minutes for cutting and guesses and up to 6 minutes for 40 folds of each strip. A family trial has yet to confirm that the three papers split within 40 folds. If all three reach the limit, `>40` is the result. No new purchases are required.

## 📐 Model

The [scene](scripts/paper_fatigue.py) checks all nine material and pose combinations in [dimensions.yaml](dimensions.yaml). Measured geometry passed for 12 × 2 cm strips with 6 cm halves, nominal shell thicknesses of 0.010, 0.008 and 0.014 cm, and poses of 0°, 48° and −48° from flat. Each finished mesh touches the table and stays within its own 4.4 cm lane. The opening displays one pose per paper and shows the opposing folds partway through the action. A pencil dot marks one face of every strip and faces up in this view. In the trial, bring the ends all the way together. The model establishes geometry only. The first tear and any differences between samples require a physical trial.

## 🔬 Checked science

- Repeated folding can break a paper strip. The standard test bends a strip back and forth under longitudinal tension until it breaks.[^2] The card uses hand pressure with a light pull and stops at the first visible split.
- Repeated flexing can weaken paper by cracking the material between fibres and sometimes loosening the bonds between them.[^3] The study measured machine flexing. For the hand test, we were unable to verify the exact microscopic cause of the first visible split. The card simplifies this to joins between fibres coming loose, and its drawing of the fibres is schematic.
- A wire paper clip can break after repeated bending. The shared idea is fatigue under repeated loading.[^4] The paper and the metal can fail by different microscopic mechanisms.
- TAPPI T 511 defines a double fold as bending the sample backwards and forwards along the same line.[^1]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Starting a tear*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Paper fatigue* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- Source paper folding and flex fatigue, and qualify the paper-clip analogy.
- **v1.1** — Replace inaccessible sources for *Paper fatigue* and update the supporting notes.
- **v1.1** — Clarify the strip-cutting step and the fatigue reason, and mark unverified claims.
- **v1.0** — Introduce *Paper fatigue* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Folding endurance of paper (MIT tester), TAPPI T 511 ballot draft, section 3.2, p. 2. <https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t511-b-2-d-1-sarg.pdf>. "one complete oscillation of the test piece, during which it is folded first backwards then forwards about the same line." Fetched 2026-12-16.

[^2]: Folding endurance of paper (MIT tester), TAPPI T 511 ballot draft, §4.3, PDF p. 2. <https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t511-b-2-d-1-sarg.pdf#page=2>. "Counter, for registering the number of double folds required to break the specimen" Fetched 2026-12-16.

[^3]: Effect of Flexing on the Mechanical Properties of Paper, E. L. Graminski, National Bureau of Standards, Fundamental Research Symposium proceedings, Conclusions, p. 781. <https://bioresources.cnr.ncsu.edu/wp-content/uploads/2022/03/1973.2.761.pdf#page=21>. "At times, interfibre debonding occurs during flexing, resulting in substantial deterioration of most physical properties in both directions of paper." Fetched 2026-12-16.

[^4]: Class Notes: Week 10, Introduction to Biological Engineering Design, MIT OpenCourseWare. <https://ocw.mit.edu/courses/20-020-introduction-to-biological-engineering-design-spring-2009/pages/lecture-and-studio-notes/wk10/>. "But bend the paperclip wide a few times and it’s likely to break." Fetched 2026-12-16.
