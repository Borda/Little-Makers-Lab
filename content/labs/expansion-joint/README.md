# 🛣️ Expansion joint

Compare how far one taped book can move toward the other before the cardboard first lifts. At the same indoor table, keep the same two strips, their alignment, the stationary book and the way you push. Reset the ruler reference at each start. If a strip stays bent or a joint in the tape comes loose, start that trial again with the same setup and a pair of flat, matching strips. Use thin, pre-cut card if the child needs help with scissors. The materials are reused cereal-box card and a little tape, estimated at CZK 0–10. Borrow scissors, a ruler and two small books.

## 📐 Model

The [scene](scripts/expansion_joint.py) shows two 12 × 5 cm strips. The Blender fit check measures 2 cm of overlap under each book and confirms contact across the full width. It checks all three starting gaps of 0, 1 and 2 cm. The render shows the 2 cm setup. The gap is available travel before the free ends meet. Actual lift, sliding at the seam, the printed page and the child-led trial still need checking in person.

## 🔎 Source

The [FHWA pavement guide](https://www.fhwa.dot.gov/publications/research/infrastructure/pavements/pccp/04122/02.cfm) describes how concrete pavement joints open and close with changes in temperature. The experiment uses book movement to represent the ends approaching as the pavement expands. It measures the room available before contact and observes what happens when the thin card ends press together.

## 📝 Changelog

- **v1.0** — Introduce *Expansion joint* with Czech and English instructions, printable illustrations and a 3D assembly model.
