# 🛣️ Expansion joint

Compare how far one taped book can move toward the other before the cardboard first lifts. At the same indoor table, keep the same two strips, their alignment, the stationary book and the way you push. Reset the ruler reference at each start. If a strip stays bent or a joint in the tape comes loose, start that trial again with the same setup and a pair of flat, matching strips. Use thin, pre-cut card if the child needs help with scissors. The materials are reused cereal-box card and a little tape, estimated at CZK 0–10. Borrow scissors, a ruler and two small books.

## 📐 Model

The [scene](scripts/expansion_joint.py) shows two 12 × 5 cm strips. The Blender fit check measures 2 cm of overlap under each book and confirms contact across the full width. It checks all three starting gaps of 0, 1 and 2 cm. The render shows the 2 cm setup. The gap is available travel before the free ends meet. Actual lift, sliding at the seam, the printed page and the child-led trial still need checking in person.

## 🔎 Source

The [Indiana DOT pavement inspection guide](https://www.in.gov/indot/div/aviation/pavement-inspection/pci-review/distresses-pcc/blowup.html) describes how hot slabs buckle where a joint is too narrow for them to expand. The experiment uses book movement to represent the ends approaching as the pavement expands. It measures the room available before contact and observes what happens when the thin card ends press together.

## 🔬 Checked science

- Hot concrete road slabs expand, and a joint that is too narrow lets them buckle or shatter.[^1] The card pushes two books by hand instead of heating anything, so it shows only the room before contact.
- The earlier card line that bridges and railway tracks have gaps is unable to verify (no readable allowed source in two attempts), so the card now names concrete roads only.

## 📝 Changelog

- **v1.1** — Add two spare strips and a blowup reference, and reword the strip-cutting steps.
- **v1.0** — Introduce *Expansion joint* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Blowup (PCC distress), Indiana IDEA pavement inspection, Indiana Department of Transportation. <https://www.in.gov/indot/div/aviation/pavement-inspection/pci-review/distresses-pcc/blowup.html>. "Blowups occur in hot weather, usually at a transverse crack or joint that is not wide enough to permit expansion of the concrete slabs." Fetched 2026-12-15.
