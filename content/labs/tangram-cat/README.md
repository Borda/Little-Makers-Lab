# 🐈 Tangram cat

How far does the cat reach from top to bottom when you turn its tail over? Make one seven-piece tangram, then use every piece once in each picture. Ages 7–12 and 35 minutes are estimates.

## ✂️ Family trial

1. An adult cuts out a 12 × 12 cm square of flat card in advance. Work indoors at a clear table. Mark 3, 6 and 9 cm along each edge and join opposite marks lightly to make a four-by-four grid. Trace the five numbered bold lines from the second building picture.
2. Before cutting, look for two large triangles, one medium triangle, two small triangles, a square and a parallelogram. Correct any misplaced lines. An adult cuts along the bold lines only and puts the scissors away. Colour one face of each piece and both faces of the tail, because it will flip.
3. Build the cat with its tail up and record three height predictions. Start with the three larger triangles, then add the head, the ears and the tail. Fit the edges together without overlaps.
4. Slide the straight edge of a sheet of A4 paper up to the paws. Lay the ruler along the straight outer edge of the left ear, with zero at the edge of the paper, and read the tip of the ear. The straight edge keeps the ruler upright, and the paper carries the lowest point across to it.
5. Move the paper down, turn only the tail over and slide the paper up to its tip. The other six pieces stay put, so the tail alone changes the height. Measure again. Last, build and measure the square.

## 📐 Geometry

The [cut coordinates](dimensions.yaml) drive the [comparison](scripts/tangram_pictures.py) and [Blender model](scripts/tangram_cat.py). The model uses 0.045 cm card for illustration. Each top face matches its original piece by vertex distances. Splitting shared edges into unit steps and cancelling opposite directions leaves the specified outer boundary. The three meshes each covered 144 cm² with seven pieces. Measured heights were 15 cm with the tail up, 12 cm for the square and 18 cm with the tail down. Both cats are 18 cm wide. Lowering the tail moves the lowest point 3 cm below the paws while the ears stay put.

Physical cutting accuracy, ease of transferring the grid and the child trial remain open. The tail turned over shares the same 6 cm edge with the purple triangle. Check whether a child keeps the paper straight when sliding it to the tip of the tail, because a tilted sheet changes the reading.

## 🧰 Supplies and sources

Estimated extra cost is CZK 0 with a clean flat box panel and a sheet of paper, borrowed pencils, ruler and scissors. No retail prices were checked.

- [NRICH, Tangrams](https://nrich.maths.org/problems/tangrams) describes the seven-piece dissection of a square. The two cat arrangements and the height comparison use the coordinates in this lab.
- The adult handles the scissors here.

## 🔬 Checked science

- The tangram is a square cut into seven pieces.[^1] The lab cuts one 12 × 12 cm square on the 3 cm grid.
- Rearranging pieces keeps the area: the same pieces cover the same area in every arrangement.[^2] The source shows it with triangles and squares, not with the height of a shape, so the changing height is only measured in this lab. The four books on the card are the same rule with whole objects.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Packing a lunch box*. Redraw the illustrations in the shared style. Add a picture guide of 7 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Tangram cat* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- **v1.1** — Add checked-science sources and explain why the seven pieces keep the same area.
- **v1.0** — Introduce *Tangram cat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tangrams, NRICH, University of Cambridge. <https://nrich.maths.org/problems/tangrams>. "The tangram is based on the dissection of a square into seven pieces." Fetched 2026-12-15.

[^2]: 1.2: Finding Area by Decomposing and Rearranging, Illustrative Mathematics Grade 6 (LibreTexts). <https://math.libretexts.org/Bookshelves/Arithmetic_and_Basic_Math/Book:_Basic_Math_(Illustrative_Mathematics_-_Grade_6)/01:_Area_and_Surface_Area/1.01:_Lessons_Reasoning_to_Find_Area/1.1.02:_Finding_Area_by_Decomposing_and_Rearranging>. "These triangles can be rearranged into a large triangle. So the large triangle has the same area as the 2 squares." Fetched 2026-12-15.
