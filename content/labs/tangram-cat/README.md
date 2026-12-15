# 🐈 Tangram cat

How far does the cat reach from top to bottom when you turn its tail over? Make one seven-piece tangram, then use every piece once in each picture. Ages 7–12 and 35 minutes are estimates.

## ✂️ Family trial

1. Work indoors at a clear table. On flat card draw a 12 × 12 cm square. Mark 3, 6 and 9 cm along each edge. Join opposite marks lightly to make a four-by-four grid. Copy the bold lines in the middle diagram. It is enlarged relative to the cats for counting grid squares. Draw the parts on your own card.
2. Before cutting, look for two large triangles, one medium triangle, two small triangles, a square and a parallelogram. Pause and correct any misplaced lines. An adult cuts out the square, then cuts along the bold lines only and puts the scissors away. Colour both faces so the tail can flip.
3. Record three height predictions. Start with the small square as the cat’s face and the two small triangles as ears. Match the body and tail. Fit the edges together without overlaps. Reassemble the original square and then the cat with its tail down. To isolate the effect of the tail, keep the other six pieces in the same positions relative to one another in both cats.
4. For each shape, align the zero of the ruler with the lowest point, then read the highest point straight up, parallel to the arrows. Avoid measuring a diagonal from a paw to an ear. Record the height beside the prediction. Recheck the joins if a piece shifts.

## 📐 Geometry

The [cut coordinates](dimensions.yaml) drive the [drawings](scripts/tangram_pictures.py) and [Blender model](scripts/tangram_cat.py). The model uses 0.045 cm card for illustration. Each top face matches its original piece by vertex distances. Splitting shared edges into unit steps and cancelling opposite directions leaves the specified outer boundary. The three meshes each covered 144 cm² with seven pieces. Measured heights were 15 cm with the tail up, 12 cm for the square and 18 cm with the tail down. Both cats are 18 cm wide. Lowering the tail moves the lowest point 3 cm below the paws while the ears stay put.

Physical cutting accuracy, ease of transferring the grid and the child trial remain open. Check whether a child can locate the bottom of the lowered tail and measure straight up.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a clean flat box panel and borrowed pencils, ruler and scissors. No retail prices were checked.

- [NRICH, Tangrams](https://nrich.maths.org/problems/tangrams) describes the seven-piece dissection of a square. The two cat arrangements and the height comparison use the coordinates in this lab.
- [Leicestershire Partnership NHS Trust, Let me cut with scissors](https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) gives guidance on supervising cutting. The adult handles the scissors here.

## 🔬 Checked science

- The tangram is a square cut into seven pieces.[^1] The lab cuts one 12 × 12 cm square on the 3 cm grid.
- Rearranging pieces keeps the area: the same pieces cover the same area in every arrangement.[^2] The source shows it with triangles and squares, not with the height of a shape, so the changing height is only measured in this lab.
- A child with scissors needs an adult watching all the time.[^3] The adult cuts here.

## 📝 Changelog

- **v1.1** — Add checked-science sources and explain why the seven pieces keep the same area.
- **v1.0** — Introduce *Tangram cat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tangrams, NRICH, University of Cambridge. <https://nrich.maths.org/problems/tangrams>. "The tangram is based on the dissection of a square into seven pieces." Fetched 2026-12-15.

[^2]: 1.2: Finding Area by Decomposing and Rearranging, Illustrative Mathematics Grade 6 (LibreTexts). <https://math.libretexts.org/Bookshelves/Arithmetic_and_Basic_Math/Book:_Basic_Math_(Illustrative_Mathematics_-_Grade_6)/01:_Area_and_Surface_Area/1.01:_Lessons_Reasoning_to_Find_Area/1.1.02:_Finding_Area_by_Decomposing_and_Rearranging>. "These triangles can be rearranged into a large triangle. So the large triangle has the same area as the 2 squares." Fetched 2026-12-15.

[^3]: Let me cut with scissors, Leicestershire Partnership NHS Trust. <https://leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2>. "Children with scissors should be supervised at all times." Fetched 2026-12-15.
