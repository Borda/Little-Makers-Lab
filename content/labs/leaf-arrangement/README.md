# 🪴 Leaves on a stem

Compare three consecutive leaf pairs on mint with three on basil. A child learns to find a pair from the side, then draw its direction as seen from above. The three observations are levels of a single shoot on each plant. They do not measure variation across a species.

## 🧪 Family trial

Borrow two labelled kitchen herbs with straight shoots. Use a stable indoor table low enough for a child to see over the pots with both feet on the floor. Pick a different shoot if a missing leaf, branch or bud hides a pair. Leave the plants intact.

1. Choose three consecutive levels of fully opened leaves. Align the upper pair left to right on each plant. Keep the pots, paper and viewing direction fixed.
2. Before looking down, predict the three directions with one line through each dot on scrap paper. Use this same prediction for both herbs.
3. Draw each observed pair as a line in the matching cell, working downwards. Follow the direction where each leaf joins the stem. A bent tip can give a misleading direction.
4. Compare the sketches with the prediction. Keep slanted lines as observed. If a fourth pair is visible below the third, predict and check its direction.

Allow about 20 minutes for ages 7–12 with an adult. Estimated extra cost is CZK 0 with borrowed pots and pencil and a reused paper scrap. No purchase price, physical trial, printed proof or child trial is recorded. In a family trial, check whether a child can follow the same shoot through all three levels.

## 🌱 Evidence

[New South Wales Flora Online](https://plantnet.rbgsyd.nsw.gov.au/cgi-bin/NSWfl.pl?lvl=fm&name=Lamiaceae&page=nswfl) describes leaves in the mint family as opposite and mostly decussate. Its [glossary](https://plantnet.rbgsyd.nsw.gov.au/cgi-bin/NSWfl.pl?glossary=yes&ill=Fig.+2+D&page=nswfl&term=decussate) explains that successive pairs then sit at right angles to one another. The NC State Extension profiles of [spearmint](https://plants.ces.ncsu.edu/plants/mentha-spicata/common-name/mint/) and [sweet basil](https://plants.ces.ncsu.edu/plants/ocimum-basilicum/) support the choice of herbs. The card turns the botanical description into a quarter turn and a drawing task. Following [Poison Control guidance on plants](https://www.poison.org/articles/plant), an adult identifies the herbs and the activity excludes tasting.

## 📐 Geometry

The [model](scripts/leaf_arrangement.py) uses [illustrative dimensions](dimensions.yaml) in centimetres. The pots have centres 12 cm apart and an outer radius of 3.6 cm. The stems meet the soil at 4 cm above the table. The openings show only the selected pairs.

Running `make model leaf-arrangement` checked all twelve leaf attachments and the opposing directions on both stems. At heights of 12, 9.5 and 7 cm the model reported projected spans of 4.8, 7.8 and 10 cm respectively. Both sequences ran across the table, front to back, then across again. No leaf crossed into the other plant's half. The sizes and exact right angles describe the illustration only.

## 📝 Changelog

- **v1.0** — Replace inaccessible sources for *Leaves on a stem* and update the supporting notes.
- **v1.0** — Introduce *Leaves on a stem* with Czech and English instructions, printable illustrations and a 3D assembly model.
