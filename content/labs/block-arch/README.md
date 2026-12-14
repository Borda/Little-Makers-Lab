# 🏗️ Block arch

Which part moves first when the folded card slides out? Compare three repetitions with the same wedges, books and pull direction. Record left, middle, right, several together or no movement. If a book shifts, stop and mark that trial separately.

## 🧪 Family trial

Work on a level indoor table, away from the edge. Draw three centred trapezoids with 6 cm and 3 cm parallel edges and 2.6 cm between them on a piece of firm, clean packing foam 2 cm thick. An adult cuts them on a mat. Fold the 9 cm side of a 9 × 8 cm strip at 3 and 6 cm to make the three sloping and flat faces in the drawing. Tape the front corners of the folded card to a pull tab with the bottom ends 6 cm apart.

Place the left and right wedges with their 3 cm faces against the form, then place the middle wedge flat on the top face. The two outer wedges also sit on the table. Slide a book against each outer foot. Pull the tab slowly straight towards yourself. Rebuild the same way twice and watch the blocks from the front. With reused foam, scrap card and borrowed tools, estimated additional materials cost is CZK 0.

## 📐 Geometry

The [model](scripts/block_arch.py) uses the [dimensions](dimensions.yaml) to check two block seams and the three form faces. The opening is 6 cm wide and about 2.60 cm high. The books meet the feet at the nominal 12 cm outer span. The 8 cm long form starts with 2 cm behind the foam and 4 cm in front. Moving it forwards by just over 4 cm clears all three wedges and leaves the books outside its path.

The model checks fit. Cutting tolerance, card stiffness, friction, stability during withdrawal, family use and print quality need physical trials.

## 💡 Sources

- The [Exploratorium arch demonstration](https://annex.exploratorium.edu/structures/francais/class-english/archedbridge.html) uses a removable form and outer supports that receive the push from the angled blocks. This card uses foam wedges on a folded card form and records movement in repeated pulls.
- The [CPSC Art and Craft Safety Guide](https://www.cpsc.gov/Safety-Education/Safety-Guides/hobbies/art-and-craft-safety-guide) informs adult supervision. The adult cuts the foam with the craft knife.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for mesh construction.
- **v1.0** — Introduce *Block arch* with Czech and English instructions, printable illustrations and a 3D assembly model.
