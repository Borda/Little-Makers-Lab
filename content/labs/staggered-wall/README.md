# 🧱 Staggered brickwork

Compare two walls with the same dimensions, thickness, foam and push point. Only the middle course changes. One wall has aligned joints. The middle course of the other overlaps the seam below by half a block on either side.

## 🧪 Family trial

On a level indoor table, draw three columns of four 4 × 2 cm rectangles on the 12 × 8 cm foam face. An adult cuts out the 12 blocks on a mat and halves one of them across its long dimension. Use firm clean packing foam. Set both walls on the same flat sheet with room behind each. First predict which wall loses more blocks from its top row. Draw a line at the back edge of each bottom left block and a target line 15 mm behind it. Push each marked block perpendicular to the wall at its centre, slowly and to the same target. Stop if anything falls. Record how many of the two top blocks fall. Rebuild in the same starting positions and repeat for three paired trials.

With reused packing foam and paper, estimated additional materials cost is CZK 0. Approximate time is 25 minutes with adult help.

## 📐 Geometry

The [model](scripts/staggered_wall.py) checks two 8 × 2 × 6 cm walls and the [dimensions](dimensions.yaml) of all courses. The centre block of the staggered middle course crosses the lower joint by 2 cm on each side. The two halves keep the total length at 8 cm. Each bottom left block has an unobstructed 15 mm path on the sheet.

The number of falling pieces depends on friction, soft foam and the accuracy of the cut and push. Geometry is checked. Physical results, printing and child testing remain unverified.

## 💡 Sources

- [Concrete Masonry & Hardscapes Association, Annotated Design and Construction Details, section 2A](https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62) distinguishes aligned and offset bonds. The card isolates overlap with dry foam, a different system from mortared or reinforced masonry.
- An adult supervises any cutting.

## 🔬 Checked science

- Masonry walls are normally laid in running bond, where the vertical joints of one course are offset from the course below.[^1] This is a trade source, so read it as a building practice, not as a measurement.
- Walls with aligned vertical joints (stack bond) need extra horizontal reinforcing steel to keep the wall continuous.[^2][^3][^4] The card uses dry foam without mortar, and "does not split into columns" is shorthand for losing that continuity.
- An adult cuts the foam with the craft knife on a cutting mat in this activity. NASA's craft guidance recommends adult help or supervision for younger children using a craft knife.[^5]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Staggered brickwork* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- Cite adult supervision for foam cutting.
- **v1.1** — Add checked-science sources on running bond and reword the reason about offset blocks.
- **v1.0** — Reuse shared 3D helpers for world-space bounding-box measurements.
- **v1.0** — Introduce *Staggered brickwork* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Annotated Design and Construction Details, section 2A Bond Patterns, Concrete Masonry & Hardscapes Association. <https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62>. "the most common is half bond, where vertical head joints of successive courses are offset by one-half the unit length." Fetched 2026-12-15.

[^2]: Annotated Design and Construction Details, section 2A Bond Patterns, Concrete Masonry & Hardscapes Association. <https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62>. "Stack bond construction typically refers to masonry laid such that the head joints are vertically aligned." Fetched 2026-12-15.

[^3]: Annotated Design and Construction Details, section 2A Bond Patterns, Concrete Masonry & Hardscapes Association. <https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62>. "To ensure structural continuity along the length of a wall constructed in stack bond" Fetched 2026-12-15.

[^4]: Annotated Design and Construction Details, section 2A Bond Patterns, Concrete Masonry & Hardscapes Association. <https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62>. "requires a minimum amount of horizontal reinforcing steel to be included." Fetched 2026-12-15.

[^5]: Winter Break Activities, Craft Stick Aircraft, NASA. <https://www.nasa.gov/wp-content/uploads/2023/12/winter-break-activities-v5.pdf?emrc=eea377>. "If completing this activity with younger children, please provide adult assistance or supervision." Fetched 2026-12-16.
