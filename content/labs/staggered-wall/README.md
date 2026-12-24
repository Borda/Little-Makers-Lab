# 🧱 Staggered brickwork

Compare two walls with the same size, foam and push. Only the middle row changes. One wall has aligned joints. The middle row of the other crosses the joint below by half a block on either side. The child counts the blocks that leave their place.

## 🧪 Family trial

Draw three columns of four 4 × 2 cm rectangles on the 12 × 8 cm foam face. An adult cuts out the 12 blocks on a mat and halves one of them, which leaves 11 whole blocks and 2 halves. Use firm clean packing foam. Lay an A4 sheet with its long side towards you on a level indoor table, away from the edge. Rule two lines 15 mm apart across its middle.

Stand both walls on the front line and draw a dot on the front of each bottom left block. Guess in which wall more blocks will move. Hold the paper with one hand and push the dot slowly with a finger of the other, until the front edge of the block reaches the back line. Stop if anything falls. Count every block that slid or turned, the dotted one included. Line both walls up again and repeat for three paired trials.

With reused packing foam and paper, estimated additional materials cost is CZK 0. Approximate time is 25 minutes. The adult only cuts the foam.

## 🎯 What the count should show

The earlier card counted blocks that fell from the top row. A slow 15 mm push under a 2 cm deep block leaves the column standing on it, so that count was likely to be zero for both walls. The card now counts the blocks that move.

- **Aligned joints** – the left column rests on the dotted block alone, so its three blocks should ride along and the right column should stay.
- **Offset joints** – the dotted block carries the left half and one side of the middle block. The bottom right block holds back the other side, so the middle block should turn. The top left block rests on the half and on the middle block. At least four blocks should move, and the top right one may turn too.

This is a friction estimate for equal blocks, not a trial result. Rough cuts, a sliding sheet or blocks that rub against each other can change the count.

## 📐 Geometry

The [model](scripts/staggered_wall.py) checks two 8 × 2 × 6 cm walls and the [dimensions](dimensions.yaml) of all rows. The middle block crosses the lower joint by 2 cm on each side. The two halves keep the total length at 8 cm. Both walls stand on the front line, 3 cm apart. Each dotted block has a 15 mm path to the back line on the sheet.

Geometry is checked. Physical results, printing and child testing remain unverified.

## 💡 Sources

- [Concrete Masonry & Hardscapes Association, Annotated Design and Construction Details, section 2A](https://www.cmha.org/wp-content/uploads/2024/03/CMU-MAN-001-03.pdf#page=62) distinguishes aligned and offset bonds. The card isolates overlap with dry foam, a different system from mortared or reinforced masonry.
- An adult does all the cutting.

## 🔬 Checked science

- Masonry walls are normally laid in running bond, where the vertical joints of one course are offset from the course below.[^1] This is a trade source, so read it as a building practice, not as a measurement.
- Walls with aligned vertical joints (stack bond) need extra horizontal reinforcing steel to keep the wall continuous.[^2][^3][^4] The card uses dry foam without mortar, and "does not split into columns" is shorthand for losing that continuity.
- A block across a joint touches one block that moves and one that stays. Friction acts against sliding between touching surfaces, so the moving block drags it along and the still one holds it back.[^6]
- An adult cuts the foam with the craft knife on a cutting mat in this activity. NASA's craft guidance recommends adult help or supervision for younger children using a craft knife.[^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Block arch*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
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

[^6]: University Physics Volume 1, §6.2 Friction, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "Friction is a force that opposes relative motion between systems in contact." Fetched 2026-12-23.

[^5]: Winter Break Activities, Craft Stick Aircraft, NASA. <https://www.nasa.gov/wp-content/uploads/2023/12/winter-break-activities-v5.pdf?emrc=eea377>. "If completing this activity with younger children, please provide adult assistance or supervision." Fetched 2026-12-16.
