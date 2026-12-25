# 🛣️ Expansion joint

Compare how far one book can slide toward the other before the card road between them rises. Each book holds one strip, taped 2 cm under its edge. The ruler stays taped to an indoor table, and the left book starts every trial at 0. Its strip then ends at 10, so the right strip starts at 12, 11 or 10 for a gap of 2, 1 or 0 cm. The child reads the travel at the edge of the left book and stops at the first rise, or at 3 cm.

A joint that arches and a strip that rides over the other both count as a rise. Keep the same strips, books and slow push. Swap a bent strip for one of the two spares. Keep the rest of the box, because each rise can bend both strips. When the spares run out, cut more with an adult and draw the centre line. Stop if the tape comes loose. The pencil centre line shows whether the strips point at each other.

A child aged 7 or older cuts thin cereal-box card with an adult nearby and does the rest alone. The materials are reused card and about 60 cm of paper tape, enough to tape on replacement strips, estimated at CZK 0–10. Borrow scissors, a ruler, a pencil and two small books with hard covers.

## 📐 Model

The [scene](scripts/expansion_joint.py) shows two 12 × 5 cm strips and two 9 × 10 × 2 cm books. The Blender fit check measures 2 cm of overlap under each book and confirms contact across the full width. It checks all three starting gaps of 0, 1 and 2 cm. The render shows the 2 cm setup with the zero of a 21.6 × 3 cm ruler at the edge of the left book. The gap is available travel before the free ends meet. Actual lift, sliding at the seam and the child-led trial still need checking in person.

## 🔎 Source

The [Indiana DOT pavement inspection guide](https://www.in.gov/indot/div/aviation/pavement-inspection/pci-review/distresses-pcc/blowup.html) describes how hot slabs buckle where a joint is too narrow for them to expand. The experiment uses book movement to represent the ends approaching as the pavement expands. It measures the room available before contact and observes what happens when the thin card ends press together.

## 🔬 Checked science

- Hot concrete road slabs expand, and a joint that is too narrow lets them buckle or shatter.[^1] The card pushes two books by hand instead of heating anything, so it shows only the room before contact.
- Some bridge decks use expansion joints sized for thermal movement.[^2] Conventional jointed rails can also have gaps for expansion between their ends.[^3] The rail reference distinguishes jointed rail from continuous welded rail. The card uses concrete roads as the example and sends the child to look for a bridge joint from the pavement.

## 📝 Changelog

- **v3.1** — Clarify the supplies, step 1 and building step 3. Allow about 60 cm of box for the strips and the spares.
- **v3.0** — Add a simpler start and a link to *A one-sheet bridge*. Set the suggested age to 7–12 instead of 6–12. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Expansion joint* and revise the trial instructions.
- **v1.2** — Align the ruler and displacement direction with the moving strip.
- Source bridge expansion joints and jointed rails.
- **v1.1** — Add two spare strips and a blowup reference, and reword the strip-cutting steps.
- **v1.0** — Introduce *Expansion joint* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Blowup (PCC distress), Indiana IDEA pavement inspection, Indiana Department of Transportation. <https://www.in.gov/indot/div/aviation/pavement-inspection/pci-review/distresses-pcc/blowup.html>. "Blowups occur in hot weather, usually at a transverse crack or joint that is not wide enough to permit expansion of the concrete slabs." Fetched 2026-12-15.

[^2]: Bridge Preservation Guide, Texas Department of Transportation, §3.1 Bridge Joints Functionality and Types, PDF p. 25. <https://www.txdot.gov/content/dam/docs/division/brg/bridge-preservation-guide.pdf#page=25>. "Bridge expansion joints are provided to accommodate movement due to temperature variations" Fetched 2026-12-16.

[^3]: Construction, Inspection and Maintenance of Mine Haulage Track, Vol. 2, U.S. Bureau of Mines, table 13, PDF p. 42, archived by CDC. <https://stacks.cdc.gov/view/cdc/234534/cdc_234534_DS1.pdf#page=42>. "JOINT GAPS FOR EXPANSION OF RAILS" Fetched 2026-12-16.
