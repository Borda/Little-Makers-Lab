# 🔺 Mirrored film kaleidoscope

One red triangle lies inside a three-sided mirror tube. How many show around one corner? The child folds the tube, closes loose shapes between two pieces of bag, guesses and counts. A quarter turn tips the shapes into a new pattern, yet the count stays the same. Two yellow squares then double it. Allow about 35 minutes for ages 7–12, indoors at a table facing a well-lit matte wall. A desk lamp turned towards the wall can help. Stop and collect the pieces if the bag comes loose.

## 🔎 Design and evidence

- The tube follows the [University of Queensland Physics Museum kaleidoscope](https://physicsmuseum.uq.edu.au/kaleidoscope) with materials from home. One 12 × 9 cm sheet of thin card with sticky mirror film folds into all three walls, so the child cuts one rectangle and tapes one seam. The earlier build needed three separate strips.
- The lines go on the back, then the sheet turns over and the outer strips lift with the shiny side in. Folding the wrong way is the likeliest first mistake, so it has a fault picture.
- The child cuts the 7 mm eyehole with scissors as a half circle on a fold. No blade is needed.
- The shapes lie between two pieces of bag taped to the walls. They stay in front of the mirrors, and the upper piece is loose enough for them to tumble. Shapes with 6 mm sides are easier to cut and see than the earlier 4 mm ones.
- An adult checks the bag, tapes over sharp film edges and keeps the small pieces away from young children. Nobody aims the tube at the sun or into a lamp. See the [family safety guide](../../guide/langs/en.md).
- Estimated material use CZK 30–80 for a small piece of mirror film or mirror card and reused packaging. Reuse scissors and a ruler. Availability and costs are unverified. Mirror card replaces both the card and the film.

## 🧪 Expected counts

| Inside           | Matching shapes around one 60° corner (count) |
| ---------------- | --------------------------------------------: |
| 1 red            |                                             6 |
| 1 red, turned    |                                             6 |
| 2 yellow squares |                                            12 |

These are predictions from the corner angle and include the real shape. Any corner gives the same count, so the child does not have to mark one. A shape behind an edge, two overlapping squares, creased film or weak light can change what a child counts. The second fault picture shows a red piece cut off by the edge.

## 📐 Geometry and proof

`make model mirror-kaleidoscope` measured a 12 cm tube, three 3 cm mirror faces, a 7 mm eyehole over the middle of the triangle and three shapes that lie clear of the walls. The eyehole stays centred through 0°, 90° and 180° turns. The 4 × 4 cm card covers the whole end and reaches 1 cm below the tube, so the toy rests on the card and its far end at 4.8°. The opening shows only the three real shapes, not the reflections. The standalone Czech illustrated and vector editions were proofed at A4. Physical assembly, pattern counts, printing and a child-led trial remain pending.

## 🧻 Tube with three different corners

The printable page builds a second tube with corners of 30°, 60° and 90°. It holds one full-size net of 100 × 71 mm with folds at 30 and 45 mm, a circle for rolls 40, 45 or 50 mm wide, the 5 × 5 cm calibration square, a record for a guess and a count at the 90° and 60° corners, and six pictures. It serves the challenge for ages 10–12. The page names the extra roll, card and film.

- **1–2.** Tape the net onto card and stick film underneath. Cut it out, fold the shiny side in and tape the seam.
- **3.** Cut out the circle that fits the roll. Fold it through the middle of the eyehole and snip the hole.
- **4.** Stand the tube on the printed triangle. Only one end matches it. Tape it on.
- **5–6.** Close the shapes between two pieces of bag. Lower the roll over the tube and tape it to the circle.

Hold the tube still towards a pale wall. The corner angle predicts four matching shapes at 90° and six at 60°. The 30° corner would show twelve. The page prints no expected count.

The [model](scripts/mirror_kaleidoscope.py) builds this tube for the narrowest and widest roll, one and two rolls long, and hides it from the opening render.

| Check                                                 | Roll 4 cm across | Roll 5 cm across |
| ----------------------------------------------------- | ---------------- | ---------------- |
| Gap between the taped prism corners and the roll (cm) | 0.107            | 0.607            |
| Mirror triangle as a share of the roll opening (%)    | 17               | 11               |

The 1.5, 2.6 and 3 cm strips give corners of 30.0°, 60.1° and 89.9°. The eyehole leaves 0.20 cm of paper before every mirror face and sits 0.92 cm off the roll axis, so the circle prints its position. The clearance includes 0.02 cm for tape. A 6 mm triangle pressed against the edge of the pocket keeps its centre 0.07 cm inside the mirror triangle, so the child may need to tap the tube until the whole shape shows.

The sizes on the page stay as they are because the net must slide into a roll. The 10 cm roll length and 4–5 cm diameter are assumptions, not measurements of local rolls. A roll narrower than 4 cm will not take the tube. In a 5 cm roll the far end can rattle, which does not move the eyehole. Print, physical and child trials of the page are pending.

## 🔬 Checked science

- Three mirrors set at 60° to each other give a pattern with six-fold symmetry.[^1] The card counts the pictures around one corner, including the real shape.
- The pattern changes when the kaleidoscope turns.[^3] The angle of the corner does not, so the count stays at six.
- Two flat mirrors at an angle make fewer images the wider the angle. At 90° three images are seen, which gives four shapes with the real one.[^2] The printed tube compares its 90° and 60° corners.

## 📝 Changelog

- **v4.2** — Rest the loose shapes on the lower edge of the triangle in step 7.
- **v4.1** — Clarify the supplies. Correct the English wording of steps 2 and 4.
- **v4.0** — Add a simpler start and a link to *Snowflake geometry*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Mirrored film kaleidoscope* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll kaleidoscope*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Add checked-science sources, redraw build 4, add a 4 × 4 cm cap, and change the predict question.
- **v1.0** — Introduce *Mirrored film kaleidoscope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Kaleidoscope, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/kaleidoscope/>. "Demonstrates multiple reflections and symmetry using kaleidoscopes (three mirrors at 60° producing six-fold symmetry)" Fetched 2026-12-23.

[^3]: Kaleidoscope, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/kaleidoscope/>. "The pattern changes as the kaleidoscope is rotated." Fetched 2026-12-23.

[^2]: Hinged Mirror Multiple Images, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/hinged-mirror-multiple-images/>. "Mirrors at a wider angle (~90°) produce fewer images — three are visible, consistent with N = 360°/90° - 1 = 3." Fetched 2026-12-23.
