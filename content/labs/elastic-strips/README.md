# 🧵 Elasticity of strips

Which fabric returns closest to its starting length? A child compares the distance between two marks on three different soft knits. A sock cuff offers a familiar example of fabric drawing back after a stretch.

## 📏 Family trial

Use clean scraps from worn-out T-shirts or leggings. Choose three different knits that stretch easily across the garment. Avoid seams, hems, holes and sewn-in elastic. The adult cuts one 14 × 2 cm strip across each garment. The child labels the samples A, B and C, lays them flat without pulling and marks each one 2 cm from both ends.

1. Check for 10 cm between the marks. Predict the relaxed distance for each strip in centimetres.
2. Hold the ends outside the marks. Keep the left mark at zero and bring the right one gently to 11 cm on the same ruler. Hold for 5 s.
3. Ease the ends back until the pull disappears. Let the strip rest flat for 10 s. Align the ruler with the left mark without pulling the cloth and record the distance to the other mark.
4. Repeat with the other two strips. Record ties when the ruler cannot distinguish the results. For the longer wait, take a second reading 60 s after easing off, without stretching again.

The [ASTM D2594/D2594M public scope](https://store.astm.org/d2594_d2594m-21.html) describes measuring fabric growth after removing a known extension. This household comparison uses that distinction. The dimensions and timing are our own choices. The results describe these samples at the reading time. They cannot establish permanent deformation, identify the fibre responsible or show which fabric takes the most force to stretch.

## ✂️ Preparation

Work at a table indoors. [NHS Lothian’s scissor guidance](https://children.nhslothian.scot/wp-content/uploads/2022/05/Learning-to-cut-with-scissors.pdf) recommends supervision and a seated cutting position. Here the adult handles the scissors and puts them away before measuring. Keep both ends low over the table. Stop if the cloth resists or starts to tear. Ease off slowly without letting the strip snap back. Replace a stiff sample with a softer scrap.

Allow about 20 minutes for ages 7–12. Estimated additional cost is CZK 0 with reclaimed scraps and an existing or borrowed ruler, fine felt-tip pen, scissors and clock with a second hand. No purchases or family trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/elastic_strips.py) uses the [dimensions in centimetres](dimensions.yaml). Running `make model elastic-strips` verified all three meshes at 14 × 2 cm with a 10 cm gap and at 15 × 2 cm with an 11 cm gap. Both grips stayed 2 cm long. The ink met the cloth and aligned with the corresponding ticks of the 15 cm scale. The saved view shows the starting arrangement.

The extended pose keeps the grip lengths and strip width fixed for illustration. Recovery, edge curl, friction, ease of reading and child usability require physical trials.

## 📝 Changelog

- **v1.0** — Introduce *Elasticity of strips* with Czech and English instructions, printable illustrations and a 3D assembly model.
