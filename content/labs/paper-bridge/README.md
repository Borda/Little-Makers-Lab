# 🌉 One-sheet bridge

The original local samples use US Letter. The current card uses A4. If the span changes, update the 15 cm caption in [meta.yaml](meta.yaml) alongside the [drawing](drawings/cover.svg) and instructions.

## 🧪 Family trial

Set two books of equal height 15 cm apart. Use three A4 sheets, one per trial. Leave the first flat. Fold both long edges up at right angles on the other sheets, 2 cm high on one and 4 cm on the other. Add identical light blocks to the centre one at a time. Stop if the paper touches the table or a block falls. Record the last number the sheet held for three seconds. Remove the blocks and swap the sheet, leaving both books in place.

## 🧱 Middle support trial

Allow another 10 minutes at an indoor table. Tape reused cardboard scraps into a stable, level stack as high as the books. Test the same intact 2 cm fold at a 15 cm gap. Keep the end books and load position fixed. In each trial read the height of the top of the same light block after 3 seconds. Have an adult hold the ruler upright beside the block with zero at the table. Read from the side with your eyes level with the top of the block. A higher reading means the middle bent less. Record equal readings if the ruler cannot resolve a difference. If the paper stays bent after unloading, start both trials again with a fresh sheet and a lighter load. The [drawing](drawings/extension.svg) shows the starting geometry and the ruler position.

## 📐 Model

The [bridge model](scripts/paper_bridge.py) shows the 2 cm folds. A 29.7 × 21 cm sheet leaves a 17 cm deck and overlaps each book by 7.35 cm. The [dimensions](dimensions.yaml) include illustrative book and block sizes. The model measures the finished meshes for the flat sheet and both folds. The deck widths are 21, 17 and 13 cm. At a 15 cm gap each end rests on 7.35 cm of book. At the optional 20 cm gap the overlap is 4.85 cm. Both gaps passed the support and block contact checks for all three profiles. Only the 2 cm fold stays in the saved scene.

The middle support measured 5 × 10 × 4 cm. Its top touches the underside of the deck, its base sits on the table and there is 5 cm between the stack and each end book. The same block stays centred over the stack. To see the support, enable **Optional centre support** in the Blender Outliner.

> [!NOTE]
> Test the load and measure the bend with real paper. The static model checks how the pieces fit together.

## 💡 Inspiration

[The Franklin Institute’s Building Bridges activity](https://fi.edu/en/science-and-education/science-recipes/building-bridges) also tests a paper bridge between two supports with weights such as coins.

The extension borrows the idea of measuring how far a structure deflects under a load. The bridge's block serves as the measuring point. [Deformation under load](https://engineeringstatics.org/Chapter_08-internal-forces.html)

## 🔬 Checked science

- A flat strip of paper sags between two supports, and folding the paper into a shape makes a stronger bridge.[^1]
- A folded edge can make a paper bridge stiffer.[^2] With the same paper, the deeper section moves material farther from the neutral axis, which increases resistance to bending.[^5]
- Engineers judge a structure by how far it bends (its deformation), which is why the extension measures the bend in millimetres.[^3]
- An intermediate support in contact with the bridge can carry part of the load down to the table. The textbook models an upward reaction at the extra support. The share of the load depends on the geometry and contacts.[^4]
- Some sheet-metal shelves use folded front and side edges.[^6] The deeper edge provides the same bending-stiffness mechanism as the paper fold.[^5]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *A one-sheet bridge* and revise the trial instructions.
- **v1.2** — Keep the span open for all three folds and show unloading, reset and the separate support comparison.
- Source folded edges, extra supports and the shelf analogy.
- **v1.1** — Replace inaccessible sources for *One-sheet bridge* and update the supporting notes.
- **v1.1** — Add checked-science sources, reword the folded-edge steps and clarify the adult measuring.
- **v1.0** — Introduce *A one-sheet bridge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Building Bridges, The Franklin Institute. <https://www.fi.edu/node/3223>. "When it’s just a flat strip, your paper isn’t very strong, and it sags between the two blocks." Fetched 2026-12-15.

[^2]: Building Bridges, The Franklin Institute. <https://www.fi.edu/node/3223>. "Test how folding your paper into different structures can make a stronger bridge." Fetched 2026-12-15.

[^5]: Estimation and Scaling in Physics, lecture 6, Bending Beams, p. 3, University of California San Diego. <https://tmurphy.physics.ucsd.edu/phys239/0102/lectures/twm_lecture6.pdf#page=3>. "I is made largest by putting mass far from the neutral axis, which is why an I-beam has the shape it does." Fetched 2026-12-16.

[^3]: Statics: Internal Forces, Engineering Statics: Open and Interactive (D. W. Baker and W. Haynes). <https://engineeringstatics.org/Chapter_08-internal-forces.html>. "The controlling design parameter for most engineering systems is deformation." Fetched 2026-12-15.

[^4]: Applied Strength of Materials for Engineering Technology, chapter 13, example 2, pp. 113–114, Barry Dupen, Indiana University – Purdue University Fort Wayne. <https://mdon.library.pfw.edu/digital/api/collection/p16776coll2/id/4359/download#page=113>. "The beam is supported at the ends and with a third support 1 meter from the right end." Fetched 2026-12-16.

[^6]: Design Guidelines, section 12, Shelves, p. 12-4, North Dakota State University Facilities Management. <https://www.ndsu.edu/sites/default/files/documents/Design_Guidelines.pdf#page=80>. "Flange shelves down 3/4” on edges, with front and bearing edges flanged back 1/2”." Fetched 2026-12-16.
