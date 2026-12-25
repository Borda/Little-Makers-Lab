# 🦋 Mirror symmetry

Where should a single flat mirror stand to complete a half-drawn butterfly? An adult tapes the mirror to a tea box, so it stands by itself. The child slides the box to three places and counts spots. A second page shows the build, the three stops and two common faults. Allow about 15 minutes for ages 4–12.

## 🧪 Family trial

Draw on an A6 sheet lying with a short edge towards the child, then turn it so the wing points to the child. Slide the box away from the child, always with the mirror parallel to the body. Count the spots on the paper in front of the mirror plus their reflections.

| Reflecting face       | Spots in front (count) | Expected total including reflections (count) |
| --------------------- | ---------------------: | -------------------------------------------: |
| A · By the wing edge  |                      0 |                                            0 |
| B · Between the spots |                      1 |                                            2 |
| C · Along the body    |                      2 |                                            4 |

These are predictions. The order leaves the complete butterfly for the last stop. Check whether a child can slide the box without knocking the mirror off, spot the change and record the counts. If the wing and image seem separated, check that the mirror stands on the body line and reaches down to the paper. A thick lower rim can hide the join. A child who looks steeply from above sees only part of the second wing.

## 📐 Geometry

The [model](scripts/mirror_butterfly.py) uses a single drawn wing on a 10.5 × 14.8 cm sheet. The long edge of the 12 × 7 cm mirror spans the drawing. A 12 × 7 × 6 cm box backs the whole mirror, and both lower edges rest on the paper. The shiny face is 4.55, 2.6 and 0 cm from the body at A, B and C. The measured minimum clearances between the mirror slab and the dark spots were 0.31, 0.36 and 1.14 cm respectively. With an eye 30 cm above the table and 35 cm in front of the body, the complete second wing needs 3.7 cm of the mirror height. The [dimensions](dimensions.yaml) describe the illustration. The child can choose the spot spacing if the mirror fits between the spots.

Only geometry is verified. The opening shows the box beside the sheet, so it does not give the answer away. A pencil in front of the mirror shows that the face reflects. A print check and physical trials with an adult and child are pending, including how well the tape holds.

## 🪞 Supplies and safety

Reuse a postcard, pencils and a full tea box, and borrow a flat shatterproof school mirror with smooth edges. A full box is heavier and harder to tip than an empty one. Estimated extra cost with these supplies is CZK 0. No purchase or local price is assumed. The adult tapes the mirror on, chooses a table away from direct sun and sets aside any damaged mirror. The child does not touch a cracked mirror.

## 📚 Sources

- [Science Teacher Guidelines, Light](https://oide.ie/wp-content/uploads/2024/02/1999_SESE_Science_Teacher_Guidelines.pdf#page=97) includes completing half a butterfly with a mirror. The three placements and spot counts turn the picture into a comparison.
- [OpenStax, Images Formed by Plane Mirrors](https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors) explains the equal distances of an object and its image from a plane mirror.
- [University of Kentucky, Exploring Mirrors](https://www.pa.uky.edu/sciworks/courses/light/mirror1.htm) describes unbreakable plastic classroom mirrors. The shaded table and the box that carries the mirror are choices for this activity.

## 🔬 Checked science

- A flat mirror forms an image behind the mirror, the same size as the object.[^1]
- The image is as far behind the mirror as the object is in front of it, so the wing and its reflection meet at the mirror.[^2] The page prints the symbols doubled in its text.
- The mirror sends light from a spot to the eye, and that light seems to come from a twin behind the mirror. A spot behind the mirror has no light path to its face, so it gets no twin.[^4]
- Stop if the mirror is chipped or cracked, since damaged glass can cut.[^3] Taping the mirror to a box at a shaded table is a setup choice for this experiment.

## 📝 Changelog

- **v3.1** — Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Spoon mirror*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Mirror symmetry* and revise the trial instructions.
- Source the broken-glass precaution.
- **v1.1** — Add checked-science sources for the mirror image and safety notes.
- **v1.0** — Introduce *Mirror symmetry* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Images Formed by Plane Mirrors, University Physics Volume 3, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors>. "Images in a plane mirror are the same size as the object, are located behind the mirror" Fetched 2026-12-15.

[^2]: Images Formed by Plane Mirrors, University Physics Volume 3, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors>. "the object distance d o d o is the same as the image distance d i d i" Fetched 2026-12-15.

[^4]: Images Formed by Plane Mirrors, University Physics Volume 3, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors>. "in front of the mirror, the rays behave exactly as if they come from behind the mirror" Fetched 2026-12-23.

[^3]: Laboratory Safety Manual, §7.4.3 Injection, Cornell University Environment, Health and Safety. <https://ehs.cornell.edu/research-safety/chemical-safety/laboratory-safety-manual/chapter-7-safe-chemical-use/74-routes-2>. "Inspect all glassware for chips and cracks before use, and immediately discard any glassware or plasticware that is damaged." Fetched 2026-12-16.
