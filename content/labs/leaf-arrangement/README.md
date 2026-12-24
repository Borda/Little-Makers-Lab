# 🪴 Leaves on a stem

Compare three consecutive leaf pairs on spearmint with three on sweet basil. A child learns to find a pair from the side, then draw its direction as seen from above. The three observations are levels of a single shoot on each plant. They do not measure variation across a species.

## 🧪 Family trial

Borrow two labelled kitchen herbs with straight shoots. Use a stable indoor table low enough for a child to see over the pots with both feet on the floor. Pick a different shoot if a missing leaf, branch or bud hides a pair. Leave the plants intact.

1. Before looking at the herbs, draw three lines through one dot on scrap paper, one line for each pair, and count the points of the star. Go over a repeated direction again. Use the same prediction for both herbs.
2. Choose three consecutive levels of fully opened leaves. Align the upper pair left to right on each plant. Keep the pots and viewing direction fixed.
3. Draw each observed pair as a line in the matching cell, working downwards. Follow the direction where each leaf joins the stem. A bent tip can give a misleading direction. Keep slanted lines as observed.
4. Count the points of the star seen from above. Lines in the same direction share their two points. Three pairs with quarter turns give four points. A stem that grew at other angles can give six, and that is a true result.
5. For ages 10–12, find a shoot with four pairs, predict the direction of the fourth and check it.

Allow about 20 minutes for ages 7–12 with an adult. Estimated extra cost is CZK 0 with borrowed pots and pencil and a reused paper scrap. No purchase price, physical trial, printed proof or child trial is recorded. In a family trial, check whether a child can follow the same shoot through all three levels. Invite a friend to sketch before revealing the table. Return the pots to their places after the demonstration and realign for a fresh trial.

## 🔬 Checked science

- In the mint family many plants have opposite leaf pairs. Spearmint and sweet basil are suitable examples.[^family][^mint][^basil]
- When consecutive pairs are at right angles, the first and third pair have the same direction, so six leaves form a star with four points from above. Observe the actual angle on each shoot.[^angle]
- Purple dead-nettle, a common wild plant, has the same arrangement and no stinging hairs.[^deadnettle]
- Use plants the adult can identify, and leave the leaves in place. The activity excludes tasting.[^plant]

## 📐 Geometry

The [model](scripts/leaf_arrangement.py) uses [illustrative dimensions](dimensions.yaml) in centimetres. The pots have centres 12 cm apart and an outer radius of 3.6 cm. The stems meet the soil at 4 cm above the table. The openings show only the selected pairs.

Running `make model leaf-arrangement` checked all twelve leaf attachments and the opposing directions on both stems. At heights of 12, 9.5 and 7 cm the model reported projected spans of 4.8, 7.8 and 10 cm respectively. Both sequences ran across the table, front to back, then across again. No leaf crossed into the other plant's half. The sizes and exact right angles describe the illustration only.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Mirror symmetry*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Leaves on a stem* and revise the trial instructions.
- **v1.1** — Align the top leaf pairs and keep the pots fixed while recording each pair’s direction.
- **v1.0** — Replace inaccessible sources for *Leaves on a stem* and update the supporting notes.
- **v1.0** — Introduce *Leaves on a stem* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^family]: Family Lamiaceae, New South Wales Flora Online, Royal Botanic Gardens Sydney. <https://plantnet.rbgsyd.nsw.gov.au/cgi-bin/NSWfl.pl?lvl=fm&name=Lamiaceae&page=nswfl>. "Leaves opposite, mostly decussate or sometimes whorled, usually simple" Fetched 2026-12-20.

[^mint]: Mint – Mentha spicata, NC State Extension Gardener Plant Toolbox. <https://plants.ces.ncsu.edu/plants/mentha-spicata/common-name/mint/>. "Leaf Arrangement: Opposite" Fetched 2026-12-20.

[^basil]: Ocimum basilicum, NC State Extension Gardener Plant Toolbox. <https://plants.ces.ncsu.edu/plants/ocimum-basilicum/>. "Simple leaves and opposite in arrangement at right angles to each other." Fetched 2026-12-20.

[^angle]: Decussate, New South Wales Flora Online glossary, Royal Botanic Gardens Sydney. <https://plantnet.rbgsyd.nsw.gov.au/cgi-bin/NSWfl.pl?glossary=yes&ill=Fig.+2+D&page=nswfl&term=decussate>. "in pairs, with successive pairs borne at right angles to each other." Fetched 2026-12-20.

[^deadnettle]: Lamium purpureum, NC State Extension Gardener Plant Toolbox. <https://plants.ces.ncsu.edu/plants/lamium-purpureum/>. "each pair is rotated 90° from the pair of leaves immediately below or above." Fetched 2026-12-24.

[^plant]: True stories for springtime: Avoiding poisons and outdoor hazards, National Capital Poison Center. <https://www.poison.org/articles/true-stories-for-springtime>. "Do NOT eat plants that you cannot positively identify." Fetched 2026-12-20.
