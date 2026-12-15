# 📄 Paper fatigue

Compare the number of folds until the first visible split in three dry papers: ordinary printer paper, notebook paper and a single smooth wall of a paper bag. Unlike the [paper bridge](../paper-bridge/README.md), where the folds change the shape before loading, this trial tracks the effect of repeatedly bending the same crease.

## 🧪 Family trial

Work at a dry, well-lit table. Cut each 12 × 2 cm strip alongside an original sheet edge, away from creases, seams and glued layers. Mark predictions before folding. Bring the two short ends together, press along the crease with one pass of a finger and reopen. Count that as one fold. Fold in the opposite direction at the same crease, press, reopen and inspect. Use the same person, motion and pressure for all three strips. Stop at the first visible split, including at a side edge, or after 40 folds. Record `>40` for a strip that reaches the limit intact. Keep the samples to look at the edge and crease together.

For comparison, TAPPI T 511 measures folding endurance by folding a paper strip back and forth under controlled tension.[^1] Here the child stops at a first visible split and applies pressure by hand. Results describe the samples and the method used. Paper thickness, grain direction and pressure can all affect a comparison. The paper types vary as whole materials. The extension tests just the direction of the strip on the same sheet. For more on fold testing and directional properties, see [TAPPI T 511](https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t511-b-2-d-1-sarg.pdf).

A grown-up supervises cutting and helps if needed. Use child-sized round-tipped scissors and cut at the table. Stop using the scissors if they slip or snag, and ask the grown-up to cut that strip. This setup follows [NHS Lothian occupational therapy guidance](https://children.nhslothian.scot/wp-content/uploads/2022/05/Learning-to-cut-with-scissors.pdf).

Estimated consumables are CZK 0–10 using offcuts and a reused bag. Borrow scissors, a ruler and a pencil from the household kit. Timing is a 20-minute planning estimate. No new purchases are required.

## 📐 Model

The [scene](scripts/paper_fatigue.py) checks all nine material and pose combinations in [dimensions.yaml](dimensions.yaml). Measured geometry passed for 12 × 2 cm strips with 6 cm halves, nominal shell thicknesses of 0.010, 0.008 and 0.014 cm, and poses of 0°, 48° and −48° from flat. Each finished mesh touches the table and stays within its own 4.8 cm lane. The opening displays one pose per paper and shows the opposing folds partway through the action. In the trial, bring the ends all the way together. The model establishes geometry only. The first tear and any differences between samples require a physical trial.

## 🔬 Checked science

- Folding a paper strip back and forth at the same crease damages the fibres until it splits, which is called material fatigue: unable to verify, the allowed sources found were blocked or missing.
- A bent wire breaks the same way: unable to verify, no allowed source opened.
- TAPPI T 511 defines a double fold as bending the sample backwards and forwards along the same line.[^1]

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Paper fatigue* and update the supporting notes.
- **v1.1** — Clarify the strip-cutting step and the fatigue reason, and mark unverified claims.
- **v1.0** — Introduce *Paper fatigue* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Folding endurance of paper (MIT tester), TAPPI T 511, section 3.2, p. 2. <https://www.tappi.org/contentassets/58af997fbe9b4f40a7545ee183554082/2025/t511-b-2-d-1-sarg.pdf>. "one complete oscillation of the test piece, during which it is folded first backwards then forwards about the same line." Fetched 2026-12-15.
