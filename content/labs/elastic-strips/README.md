# 🧵 Elasticity of strips

Which fabric returns closest to its starting length? A child compares the distance between two marks on three different soft knits. A sock cuff offers a familiar example of fabric drawing back after a stretch.

## 📏 Family trial

Use clean scraps from worn-out T-shirts or leggings. Choose three different knits that stretch easily across the garment. Avoid seams, hems, holes and sewn-in elastic. The adult cuts one 14 × 2 cm strip across each garment. A T-shirt, leggings and tights make a useful set because their elastic content often differs. The child letters one end of each sample, lays it flat without pulling, draws the first mark 2 cm from the lettered end and the second at 10 cm on a ruler whose zero sits on the first.

1. Check for 10 cm between the marks. Predict how many millimetres past 10 cm the second mark will rest on each strip.
2. Hold the ends outside the marks. Keep the first mark at zero and bring the second one gently to 13 cm on the same ruler. Hold for 5 s. Swap a fabric that resists for a softer one, so that every strip gets the same pull.
3. Ease the ends back until the pull disappears. Let the strip rest flat for 10 s. Put zero on the first mark without pulling the cloth and count the millimetre divisions from 10 cm to the second mark.
4. Repeat with the other two strips. Record ties when the ruler cannot distinguish the results. For the longer wait, take a second reading 60 s after easing off, without stretching again.

ASTM D2594/D2594M-21 distinguishes how far fabric stretches from how much longer it stays after release. [Fouda and Eldeeb](https://mej.researchcommons.org/home/vol51/iss2/4/) use the same distinction when testing knitted fabrics. The pull from 10 to 13 cm is a 30% extension. It lies inside the 20–50% range used to test cotton and spandex knits.[^3] An earlier 1 cm pull was likely to leave a difference too small for a felt-tip mark. This household comparison uses its own dimensions and timing. The results describe these samples at the reading time. They cannot establish permanent deformation, identify the fibre responsible or show which fabric takes the most force to stretch.

## ✂️ Preparation

Work at a table indoors. The adult handles the scissors and puts them away before measuring. Keep both ends low over the table. Stop if the cloth resists or starts to tear. Ease off slowly without letting the strip snap back. Replace a stiff sample with a softer scrap.

Allow about 20 minutes for ages 7–12. Estimated additional cost is CZK 0 with reclaimed scraps and an existing or borrowed ruler, fine felt-tip pen, scissors and clock with a second hand. No purchases or family trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/elastic_strips.py) uses the [dimensions in centimetres](dimensions.yaml). Running `make model elastic-strips` verified all three meshes at 14 × 2 cm with a 10 cm gap and at 17 × 2 cm with a 13 cm gap. Both grips stayed 2 cm long. The ink met the cloth and aligned with the corresponding ticks of the 15 cm scale. The saved view shows the starting arrangement.

The extended pose keeps the grip lengths and strip width fixed for illustration. Recovery, edge curl, friction, ease of reading and child usability require physical trials.

## 🔬 Checked science

- A fabric that was stretched and then released can stay longer than it started, which testers call fabric growth.[^1] The standard measures growth after a known extension is removed; the card's 13 cm pull and 10 s rest are our own choices.
- Some fabrics are chosen because they stretch and then recover to their original shape.[^2]
- Pulling changes the shape of the knitted loops.[^4] The drawing shows eight simplified loops of one row. Real loops also hook into the rows above and below.
- A knit with elastic thread recovers more at once and keeps less extra length than all-cotton cloth.[^5] The card says "less", because fibre, knitting and finishing also matter. An elastic thread is not the only thing that draws a knit back.
- The sock top: unable to verify in an allowed source about socks. The case rests on the general recovery of elastic knits above.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Three-strand yarn rope*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Strip elasticity* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and measure the extra millimetres past 10 cm instead of the gap.
- **v1.0** — Introduce *Elasticity of strips* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Senthilkumar, Sounderraj and Anbumani, Effect of Spandex Input Tension, Spandex Linear Density and Cotton Yarn Loop Length on Dynamic Elastic Behavior of Cotton/Spandex Knitted Fabrics, §2.4, Journal of Textile and Apparel, Technology and Management (NC State University). <https://jtatm.textiles.ncsu.edu/index.php/JTATM/article/download/3125/1801/14113>. "dynamic work recovery at 20%, 30%, 40% and 50% extension" Fetched 2026-12-24.

[^1]: Fouda and Eldeeb, The Effect of Polyester and Lycra Loop lengths on the Recovery Properties of Single Jersey Knitted Fabrics, abstract, Mansoura Engineering Journal. <https://mej.researchcommons.org/home/vol51/iss2/4/>. "the fabric does not fully return to its original shape" Fetched 2026-12-20. The next sentence identifies fixed elongation as the method for measuring growth.

[^2]: Jovanović, Penava and Vrljičak, Impact of the Elastane Percentage on the Elastic Properties of Knitted Fabrics under Cyclic Loading, §1, Materials (PubMed Central). <https://pmc.ncbi.nlm.nih.gov/articles/PMC9570736/>. "The purpose of the knitted fabric is to follow this elongation and to recover after relaxation." Fetched 2026-12-20.

[^4]: Senthilkumar, Sounderraj and Anbumani, Effect of Spandex Input Tension, Spandex Linear Density and Cotton Yarn Loop Length on Dynamic Elastic Behavior of Cotton/Spandex Knitted Fabrics, §1, Journal of Textile and Apparel, Technology and Management (NC State University). <https://jtatm.textiles.ncsu.edu/index.php/JTATM/article/download/3125/1801/14113>. "In the knit fabrics, the loops can be rearranged to overcome distortion in the length to width caused by stretching tensions" Fetched 2026-12-24.

[^5]: Senthilkumar, Sounderraj and Anbumani, Effect of Spandex Input Tension, Spandex Linear Density and Cotton Yarn Loop Length on Dynamic Elastic Behavior of Cotton/Spandex Knitted Fabrics, §1, Journal of Textile and Apparel, Technology and Management (NC State University). <https://jtatm.textiles.ncsu.edu/index.php/JTATM/article/download/3125/1801/14113>. "immediate recovery, extension and resiliency are higher for Lycra blended fabric, but its delayed recovery and permanent set was lower than 100 % cotton fabric" Fetched 2026-12-24.
