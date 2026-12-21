# 🧰 Swing-out shelf

Make a little shelf that swings out and down. Its two arms connect a fixed carton to the shelf back. The two arms have matching lengths and their hinges are 6 cm apart on both faces. Together the four hinge axes form a parallelogram that changes its angles while keeping opposite sides parallel. The shelf back stays upright and the folded deck stays level. [Rice University, quadrilateral proofs](https://rusmp.rice.edu/sites/g/files/bxs3761/files/inline-files/Geometry_Module.pdf#page=208)

## 🧪 Compare three positions

1. Cut two 8 × 6 cm strips and one 13 × 6 cm rectangle. Bend the rectangle across its width, 5 cm in from a short edge, to make the level deck and upright back. Mark two hinge lines 1 and 7 cm up from the base of the back. Make two corresponding lines 4 and 10 cm high on the 12 cm wide face of the closed box. Centre each 6 cm wide strip on its two marks.
2. Hold the two upright faces opposite each other with the deck pointing out. Leave 5 mm between every arm end and its wall. Join each end to its mark with a strip of flexible cloth tape above and another below, sticky sides touching across the hinge gap. Secure the box to the table with tape. Support the shelf by its outer edge while moving it.
3. Predict whether the deck will stay level. Use a ruler horizontally to set the distance between the carton face and the shelf back. At each gap of 4, 6 and 8 cm, hold the empty shelf still while an adult reads the front and back deck heights with the ruler vertical. Record both heights from the same level table and compare them within each position.

## 📐 Geometry

The [model](scripts/sliding_shelf.py) uses the [nominal cardboard dimensions](dimensions.yaml), including 2 mm material and a 5 mm gap at each arm end. The ideal hinge centres sit 9 cm apart along each arm. The mesh checks matched front and back deck heights of 19.26, 17.91 and 15.32 cm at the three positions. The minimum modelled arm-to-wall clearance is 0.133 cm at the 4 cm gap. The ideal hinges set the geometry. Before a physical trial, check that the tape folds freely, the carton stays fixed and the folded cardboard keeps its angle. Print, physical and child trials are pending.

## 🧷 Supplies and safety

Reuse packaging card and a rigid box. Allow an estimated CZK 10–30 for cloth tape from household supplies and borrow scissors and a ruler. Work at a level indoor table. An adult holds the parts during taping and helps read the ruler. Keep fingers clear of the folding joints and keep the deck empty. Stop if tape peels or the box moves.

## 🔬 Checked science

- In a parallelogram four-bar linkage the shelf back, which is the coupler, keeps its orientation while the arms swing, so it stays upright.[^1] We apply the geometry theorem to the four hinge centres, assuming rigid bars, exact hinges and uncrossed arms. A taped cardboard version only approximates it, so a small tilt is possible.

## 📝 Changelog

- **v3.0** — Add the printable *Shelf, two strips and gauges* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Swing-out shelf* and revise the trial heading.
- **v1.2** — Rewrite the measuring step with drawn lines, and add checked-science sources on the linkage.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Swing-out shelf* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Geometry Module, Quadrilateral Proofs, p. 4-26, Rice University. <https://rusmp.rice.edu/sites/g/files/bxs3761/files/inline-files/Geometry_Module.pdf#page=208>. "If the opposite sides of a quadrilateral are congruent, then the quadrilateral is a parallelogram." Fetched 2026-12-20.
