# 🔺 Mirrored film kaleidoscope

Turn a three-sided mirror tube and count copies of a red triangle around the same corner. Use the same tube, room lighting and viewing distance for all three positions. Run the trial at an indoor table, facing a well-lit matte wall. A desk lamp turned toward the wall can help. Stop and collect any loose pieces if the sealed end opens.

## 🔎 Design and evidence

- Three plane mirrors at 60° produce a repeated symmetric pattern. The tube follows the [University of Queensland Physics Museum kaleidoscope](https://physicsmuseum.uq.edu.au/kaleidoscope), with flexible adhesive mirror film on stiff card, a bag sealed against the broad opening and translucent packaging scraps. The geometry does not establish how many distinct red shapes a child can count. A piece at a seam, distorted film, weak light or a wandering eye can change the visible count.
- Ask an adult to cut the eyehole, seal the scraps and check the finished edges. Use the room light reflected by the wall. See the [family safety guide](../../guide/langs/en.md).
- Estimated material use CZK 30–80 for a small piece of mirror film or borrowed mirror card and reused packaging. Reuse scissors and a ruler. Availability and costs are unverified.

## 📐 Geometry and proof

`make model mirror-kaleidoscope` measured a 12 cm tube, three 3 cm mirror faces, a 7 mm centred aperture and clearance in the sealed pouch. The aperture stays centred through 0°, 90° and 180° turns. The standalone Czech illustrated and vector cards were proofed at A4. Physical assembly, pattern counts, printing and a child-led trial remain pending.

## 🧻 Toilet-roll kaleidoscope

An optional printable page, *Kaleidoskop z ruličky* (*Toilet-roll kaleidoscope*), turns a toilet roll, or two rolls taped end to end, into a looking tube. The page holds full-size 15, 26 and 30 mm strip gauges, an eye-disc target with 40, 45 and 50 mm circles, the 5 × 5 cm calibration square, an unruled record for a guess and a count at the 60° and 90° corners, and eight pictures. The third challenge uses the following picture sequence.

- **1–2.** Use a pencil to mark the 10 cm roll length. An adult cuts one card strip and one matching mirror film strip for each gauge. Cover the card with the film, tape every edge and fold the 30, 15 and 26 mm strips with the shiny faces inside.
- **3–5.** Trace the roll on the matching circle. An adult cuts the disc and the 7 mm eyehole at the cross. Tape the prism over the printed triangle.
- **6–7.** An adult seals the three translucent shapes between a piece of clear bag and baking paper across the open prism end. Fold the tape onto the prism walls. Turn the prism pocket down and slide it into the roll. Tape the disc to the rim.
- **8.** This roll activity replaces card steps 1–4. Hold the roll still towards a bright wall. Guess and count the red triangles at the marked 60° and 90° corners in one view.

Both corners share the shapes, the light and the eyehole, so the corner angle is the only difference between the two counts. The third challenge on the card points to the page, and the adult box adds taping the film edges. The card's 3 cm tube does not fit a roll, so the page uses new strips.

The [model](scripts/mirror_kaleidoscope.py) builds the roll version for the narrowest and widest roll, one and two rolls long, and hides it from the opening render.

| Check                                                 | Roll 4 cm across | Roll 5 cm across |
| ----------------------------------------------------- | ---------------- | ---------------- |
| Gap between the taped prism corners and the roll (cm) | 0.107            | 0.607            |
| Mirror triangle as a share of the roll opening (%)    | 17               | 11               |

The 1.5, 2.6 and 3 cm strips give corners of 30.0°, 60.1° and 89.9°. The mirror triangle has a 0.549 cm inradius, so the 7 mm eyehole leaves 0.20 cm of card before every mirror face. The eyehole sits 0.92 cm off the roll axis, so the target prints its position instead of using the centre of the roll. The clearance includes a 0.02 cm allowance for the tape on the film edges. The prism is as long as the tube, so the eye disc rests on the near rim and the pocket and paper stand 0.26 cm beyond the far rim. The end pocket follows the prism's card outline, which is 0.1 cm wider than the mirror triangle on every side. A 3.5 mm triangular shape pressed against the pocket edge still has its centre 0.001 cm inside the mirror triangle, so at least half of it stays over the mirrors. One roll needs 10 × 7.1 cm of film, which fits the card route's 12 × 9 cm piece. Two rolls need 20 × 7.1 cm. The roll and baking paper are reused, so the cost stays within the estimate above.

The 10 cm roll length and 4–5 cm diameter are design assumptions, not measurements of local rolls. A roll narrower than 4 cm across will not take the prism. In a 5 cm roll only the eye disc holds the prism, so its far end can move up to 0.6 cm and rattle. This does not move the eyehole relative to the mirrors, and the page has no packing step. A shape pressed against the pocket edge is half hidden behind a wall, so the child may need to tap the tube until the red shape lies clear of the edges. The mirror triangle covers only 11–17% of the roll opening, so a pocket across the whole roll end would hide the shapes; the page puts the pocket on the prism instead. The eye disc is printer paper, not card. The model makes no prediction about how many copies a child counts. Weak light, creased film, a shape on a seam or a slightly wrong corner can change the count. The page prints no expected count. Print, physical, picture-sequence and child trials of the page are pending.

## 🔬 Checked science

- Three mirrors set at 60° to each other give a pattern with six-fold symmetry, six copies around a point.[^1] The card counts copies around one corner of the pattern.
- Two flat mirrors at an angle make fewer images the wider the angle: at 90° three images are seen (360°/90° - 1).[^2] This counts the images in a hinged pair; the card's right-angle challenge asks for the copies including the real shape.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Mirrored film kaleidoscope* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll kaleidoscope*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Add checked-science sources, redraw build 4, add a 4 × 4 cm cap, and change the predict question.
- **v1.0** — Introduce *Mirrored film kaleidoscope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Kaleidoscope, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/kaleidoscope/>. "Demonstrates multiple reflections and symmetry using kaleidoscopes (three mirrors at 60° producing six-fold symmetry)" Fetched 2026-12-15.

[^2]: Hinged Mirror Multiple Images, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/hinged-mirror-multiple-images/>. "Mirrors at a wider angle (~90°) produce fewer images — three are visible, consistent with N = 360°/90° - 1 = 3." Fetched 2026-12-15.
