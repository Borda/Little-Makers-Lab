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

## 📝 Changelog

- **v1.0** — Introduce *Tangram cat* with Czech and English instructions, printable illustrations and a 3D assembly model.
