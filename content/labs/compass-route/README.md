# 🧭 Route by cardinal directions

Work at a level indoor table. Cut a 19 × 19 cm and a 10 × 10 cm square from one sheet of A4 paper with 5 mm squares. Rule a five-by-five grid of 3 cm cells on the larger square, inside a 2 cm margin. Label the columns from left to right and the rows from top to bottom, and colour A1 red. Draw a compass rose on the smaller square. Label its up, right, down and left arrows north, east, south and west, and draw the north arrow red and the others blue. For this tabletop trial the paper rose defines the agreed directions. It can be lined up with an independently known direction outdoors, if desired. Lay the rose 5 cm to the right of the grid and leave it in place. Stop and reset if the rose slides or there is too little space to turn the grid. Reused paper and a spare game piece or small coin cost an estimated CZK 0–10.

## 🧪 Compare three grid orientations

Begin each trial at the centre square, C3. Keep the route fixed at two squares east, one north and one west. Write all three guesses before the first trial. Start with A1 at the top left, seen from the child's seat. Turn the grid clockwise by a quarter turn before each later trial, leaving the rose still, so A1 moves to the top right and then to the bottom right. Read the label of the landing square relative to the grid. The landings are D2, B2 and B4. One square lies between the first two, which answers the challenge for ages 7–9. Three quarter turns clockwise in the challenge for ages 10–12 land at D4. The same arrows describe the movements across the table in every trial.

If the counter reaches the same square every time, the child is probably following the letters on the grid instead of the rose.

## 📐 Geometry

The [model](scripts/compass_route.py) uses 3 cm cells on a 19 cm sheet, a wooden counter and a separate 10 cm paper square with 3 cm arrows. It measures the cells and verifies the route fits all four orientations, the landing cells match the predicted IDs, the labels fit the margin and the counter footprint fits each cell. The counter measured 1.64 cm across inside a 2.88 cm inked cell. The corners of the turning sheet pass 1.06 cm from the rose card, so the 5 cm gap is enough. The opening shows the first trial ready to start. The pictures leave the letters off the rose because they differ between languages. Physical assembly, printing and child trials are pending.

## 🔬 Checked science

- The rose marks the four cardinal directions, as a compass does.[^1] The card uses a paper rose with an agreed direction on the table.
- On a walk, a map is turned so that its north points north.[^2] Things on the map then lie in the same direction as in the landscape.[^3]

## 📝 Changelog

- **v3.1** — Clarify step 2 and building step 4.
- **v3.0** — Add a simpler start and a link to *Markers past a bend*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Route by cardinal directions* and revise the trial instructions.
- **v1.1** — Keep the direction reference fixed while turning the grid and resetting the start square.
- **v1.0** — Introduce *Route by cardinal directions* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Finding Your Way with Map and Compass, U.S. Geological Survey, From Here to There. <https://pubs.usgs.gov/fs/2001/0035/report.pdf>. "Most compasses are marked with the four cardinal points—north, east, south, and west" Fetched 2026-12-20.

[^2]: 2013 Trails Challenge Guidebook, Orienting a Map with Your Compass, East Bay Regional Park District. <https://www.ebparks.org/sites/default/files/2013-trails-challenge-guidebook.pdf#page=5>. "By orienting a map, you are positioning it so its north is actually pointing north" Fetched 2026-12-24.

[^3]: The same guidebook page. <https://www.ebparks.org/sites/default/files/2013-trails-challenge-guidebook.pdf#page=5>. "You should be able to look in any direction and see the objects represented on the map in the same direction." Fetched 2026-12-24.
