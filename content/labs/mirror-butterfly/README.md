# 🦋 Mirror symmetry

Where should a single flat mirror stand to complete a half-drawn butterfly? The one-page card uses two spots to distinguish a complete butterfly from a reflection of just the wing tip. Allow about 15 minutes for ages 4–12 with an adult.

## 🧪 Family trial

Lay an A6 sheet on the table with a short edge towards the child. Keep the drawing, viewing side and upright mirror angle fixed. Move the mirror parallel to the body, always facing the left wing tip. Count the spots on the paper in front of the mirror plus their reflections. Ignore anything visible over or around the mirror.

| Reflecting face   | Spots in front (count) | Expected total including reflections (count) |
| ----------------- | ---------------------: | -------------------------------------------: |
| Along the body    |                      2 |                                            4 |
| Between the spots |                      1 |                                            2 |
| Left of both      |                      0 |                                            0 |

These are predictions. Check whether a child can find the complete butterfly, spot the change and record the counts. If the wing and image seem separated, check that the reflective surface runs down to the paper. A thick lower rim can hide the join.

## 📐 Geometry

The [model](scripts/mirror_butterfly.py) uses a single drawn wing on a 10.5 × 14.8 cm sheet. The long edge of the 12 × 7 cm mirror spans the drawing. Its shiny face is 0, 2.6 and 4.55 cm to the left of the body in the three checks. The measured minimum clearances between the mirror slab and the dark spots were 1.14, 0.36 and 0.31 cm respectively. The [dimensions](dimensions.yaml) describe the illustration. The child can choose the spot spacing if the mirror fits between the spots.

Only geometry is verified. The render shows the mirror at the body. A print check and physical trials with an adult and child are pending.

## 🪞 Supplies and safety

Reuse a postcard and pencils and borrow a flat shatterproof school mirror with smooth edges. Estimated extra cost with these supplies is CZK 0. No purchase or local price is assumed. The adult holds the top edge indoors away from direct sun and sets aside any damaged mirror.

## 📚 Sources

- [Science Teacher Guidelines, Light](https://oide.ie/wp-content/uploads/2024/02/1999_SESE_Science_Teacher_Guidelines.pdf#page=97) includes completing half a butterfly with a mirror. The three placements and spot counts turn the picture into a comparison.
- [OpenStax, Images Formed by Plane Mirrors](https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors) explains the equal distances of an object and its image from a plane mirror.
- [University of Kentucky, Exploring Mirrors](https://www.pa.uky.edu/sciworks/courses/light/mirror1.htm) describes unbreakable plastic classroom mirrors. The shaded table and adult grip are precautions for this activity.

## 🔬 Checked science

- A flat mirror forms an image behind the mirror, the same size as the object.[^1]
- The image is as far behind the mirror as the object is in front of it, so the wing and its reflection meet at the mirror.[^2] The page prints the symbols doubled in its text.
- Stop if the mirror is chipped or cracked, since damaged glass can cut.[^3] Holding the top edge at a shaded table is a setup choice for this experiment.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Mirror symmetry* and revise the trial instructions.
- Source the broken-glass precaution.
- **v1.1** — Add checked-science sources for the mirror image and safety notes.
- **v1.0** — Introduce *Mirror symmetry* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Images Formed by Plane Mirrors, University Physics Volume 3, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors>. "Images in a plane mirror are the same size as the object, are located behind the mirror" Fetched 2026-12-15.

[^2]: Images Formed by Plane Mirrors, University Physics Volume 3, OpenStax. <https://openstax.org/books/university-physics-volume-3/pages/2-1-images-formed-by-plane-mirrors>. "the object distance d o d o is the same as the image distance d i d i" Fetched 2026-12-15.

[^3]: Laboratory Safety Manual, §7.4.3 Injection, Cornell University Environment, Health and Safety. <https://ehs.cornell.edu/research-safety/chemical-safety/laboratory-safety-manual/chapter-7-safe-chemical-use/74-routes-2>. "Inspect all glassware for chips and cracks before use, and immediately discard any glassware or plasticware that is damaged." Fetched 2026-12-16.
