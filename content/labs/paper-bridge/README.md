# 🌉 One-sheet bridge

The original local samples use US Letter. The current card uses A4. If the span changes, update the 15 cm caption in [meta.yaml](meta.yaml) alongside the [drawing](drawings/cover.svg) and instructions.

## 🧪 Family trial

Set two books of equal height 15 cm apart. Use three A4 sheets, one per trial. Leave the first flat. Fold both long edges up at right angles on the other sheets, 2 cm high on one and 4 cm on the other. Add identical light blocks to the centre one at a time. Record the largest number each bridge holds for three seconds.

## 🧱 Middle support trial

Allow another 10 minutes at an indoor table. Tape reused cardboard scraps into a stable, level stack as high as the books. Test the same intact 2 cm fold at a 15 cm gap. Keep the end books and load position fixed. In each trial read the height of the top of the same light load after 3 seconds. A higher reading means the middle bent less. Record equal readings if the ruler cannot resolve a difference. If the paper stays bent after unloading, start both trials again with a fresh sheet and a lighter load. The [drawing](drawings/extension.svg) shows the starting geometry and the ruler position.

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
- A folded edge that stands tall makes the sheet bend less. The source confirms that folding strengthens a paper bridge but does not state the depth rule behind it, so the card's cause chain (a taller edge bends less) stays a simplified model.[^2]
- Engineers judge a structure by how far it bends (its deformation), which is why the extension measures the bend in millimetres.[^3]
- A middle support carries part of the load straight down to the table: unable to verify.
- Metal shelves have folded edges for the same reason: unable to verify.

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *One-sheet bridge* and update the supporting notes.
- **v1.1** — Add checked-science sources, reword the folded-edge steps and clarify the adult measuring.
- **v1.0** — Introduce *A one-sheet bridge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Building Bridges, The Franklin Institute. <https://www.fi.edu/node/3223>. "When it’s just a flat strip, your paper isn’t very strong, and it sags between the two blocks." Fetched 2026-12-15.

[^2]: Building Bridges, The Franklin Institute. <https://www.fi.edu/node/3223>. "Test how folding your paper into different structures can make a stronger bridge." Fetched 2026-12-15.

[^3]: Statics: Internal Forces, Engineering Statics: Open and Interactive (D. W. Baker and W. Haynes). <https://engineeringstatics.org/Chapter_08-internal-forces.html>. "The controlling design parameter for most engineering systems is deformation." Fetched 2026-12-15.
