# 🧵 Elasticity of strips

Which fabric returns closest to its starting length? A child compares the distance between two marks on three different soft knits. A sock cuff offers a familiar example of fabric drawing back after a stretch.

## 📏 Family trial

Use clean scraps from worn-out T-shirts or leggings. Choose three different knits that stretch easily across the garment. Avoid seams, hems, holes and sewn-in elastic. The adult cuts one 14 × 2 cm strip across each garment. The child labels the samples A, B and C, lays them flat without pulling and marks each one 2 cm from both ends.

1. Check for 10 cm between the marks. Predict the relaxed distance for each strip in centimetres.
2. Hold the ends outside the marks. Keep the left mark at zero and bring the right one gently to 11 cm on the same ruler. Hold for 5 s.
3. Ease the ends back until the pull disappears. Let the strip rest flat for 10 s. Align the ruler with the left mark without pulling the cloth and record the distance to the other mark.
4. Repeat with the other two strips. Record ties when the ruler cannot distinguish the results. For the longer wait, take a second reading 60 s after easing off, without stretching again.

ASTM D2594/D2594M-21 distinguishes how far fabric stretches from how much longer it stays after release. [Fouda and Eldeeb](https://mej.researchcommons.org/home/vol51/iss2/4/) use the same distinction when testing knitted fabrics. This household comparison uses its own dimensions and timing. The results describe these samples at the reading time. They cannot establish permanent deformation, identify the fibre responsible or show which fabric takes the most force to stretch.

## ✂️ Preparation

Work at a table indoors. The adult handles the scissors and puts them away before measuring. Keep both ends low over the table. Stop if the cloth resists or starts to tear. Ease off slowly without letting the strip snap back. Replace a stiff sample with a softer scrap.

Allow about 20 minutes for ages 7–12. Estimated additional cost is CZK 0 with reclaimed scraps and an existing or borrowed ruler, fine felt-tip pen, scissors and clock with a second hand. No purchases or family trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/elastic_strips.py) uses the [dimensions in centimetres](dimensions.yaml). Running `make model elastic-strips` verified all three meshes at 14 × 2 cm with a 10 cm gap and at 15 × 2 cm with an 11 cm gap. Both grips stayed 2 cm long. The ink met the cloth and aligned with the corresponding ticks of the 15 cm scale. The saved view shows the starting arrangement.

The extended pose keeps the grip lengths and strip width fixed for illustration. Recovery, edge curl, friction, ease of reading and child usability require physical trials.

## 🔬 Checked science

- A fabric that was stretched and then released can stay longer than it started, which testers call fabric growth.[^1] The standard measures growth after a known extension is removed; the card's 11 cm pull and 10 s rest are our own choices.
- Some fabrics are chosen because they stretch and then recover to their original shape.[^2]
- Elastic threads pull the knitted loops back, as in a sock top, and without them the loops return only partly: unable to verify, no allowed source found.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Strip elasticity* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and measure the extra millimetres past 10 cm instead of the gap.
- **v1.0** — Introduce *Elasticity of strips* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fouda and Eldeeb, The Effect of Polyester and Lycra Loop lengths on the Recovery Properties of Single Jersey Knitted Fabrics, abstract, Mansoura Engineering Journal. <https://mej.researchcommons.org/home/vol51/iss2/4/>. "the fabric does not fully return to its original shape" Fetched 2026-12-20. The next sentence identifies fixed elongation as the method for measuring growth.

[^2]: Jovanović, Penava and Vrljičak, Impact of the Elastane Percentage on the Elastic Properties of Knitted Fabrics under Cyclic Loading, §1, Materials (PubMed Central). <https://pmc.ncbi.nlm.nih.gov/articles/PMC9570736/>. "The purpose of the knitted fabric is to follow this elongation and to recover after relaxation." Fetched 2026-12-20.
