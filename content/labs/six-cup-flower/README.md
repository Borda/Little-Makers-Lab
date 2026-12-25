# 🌼 Cup flower

How many matching cups stand tightly around one cup, and what changes when a bowl takes the middle? The [mosaic without gaps](../gapless-mosaic/README.md) cuts out shapes and looks for bare spots on a card. Here the child cuts nothing and counts neighbours around one round thing.

## 🔍 Trial design

All cups stand upside down, so their widest part, the rim, lies on the table and touches the neighbours there. The rings are numbers of whole cups. With cups 8 cm wide the rims leave room for 6 around a cup, 9 around a 16 cm bowl, 7 around a 12 cm bowl and 4 around a toilet roll tube 4.5 cm wide. The ring around a cup closes exactly, the others keep a gap smaller than one cup. Twelve cups are enough for a bowl up to 20 cm wide with one cup left to squeeze in. The third row of the table belongs to the middle that the child picks in a challenge. The order stays the same for cups 7 to 9 cm wide, though the two bowls can hold one cup more or fewer.

The sixth cup has no spare room. If it does not slip in, the cups have crept away from the middle, which is why step 2 asks for two contacts and the adult box tells the child to push them back. Paper and thin plastic rims also give a little. The English title leaves out the number, because it is the answer to the question.

Everything can come from the kitchen. A pack of 12 paper cups is estimated at CZK 20–40. The first ring takes about 5 minutes, the second about 6 and the dots about 2.

No family has tried the activity yet. A trial must confirm that children aged 4–6 close the first ring without help.

## 📐 Geometry

Run `make model six-cup-flower` from the repository root. The model checks the width of the cups and the bowl on their meshes, the contacts of the unfinished flower in the opening, the clearance between the flower, the bowl and the tower, and the nesting of the stacked cups. It also places the full ring around every middle, measures the gap between neighbouring cups and confirms that one more cup would not fit.

## 🔬 Checked science

- Six circles fit around an equal one, because each takes an angle of 60 degrees.[^1] Each of them touches the middle one and both neighbours.
- The count depends only on how the width of the middle compares with the width of the circles around it, and a larger middle takes more.[^2][^3] The card says this with the longer rim. The number of cups does not grow in step with the length of the rim, so the card claims only "more".
- The chairs around a table are an everyday comparison. They keep gaps for elbows, so they do not touch like the cups.

## 📝 Changelog

- **v1.1** — Correct the English wording of the simpler start. Redraw the walkthrough.
- **v1.0** — Introduce *Cup flower* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Seven Circles I, Illustrative Mathematics. <https://tasks.illustrativemathematics.org/content-standards/HSG/SRT/C/tasks/707>. "There are 360 degrees in a circle so the circle can be divided into 6 angles each measuring 60 degrees." Fetched 2026-12-24.

[^2]: Coins in a circular pattern, Illustrative Mathematics. <https://tasks.illustrativemathematics.org/content-standards/HSG/MG/A/tasks/720>. "depends only on the fraction r/s" Fetched 2026-12-24.

[^3]: Coins in a circular pattern, Illustrative Mathematics. <https://tasks.illustrativemathematics.org/content-standards/HSG/MG/A/tasks/720>. "To fit more circles, we need a larger value for r/s." Fetched 2026-12-24.
