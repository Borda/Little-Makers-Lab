# 🧭 Route by cardinal directions

Work at a level indoor table. Draw a five-by-five grid and label the columns from left to right and the rows from top to bottom. Draw a compass rose on a second sheet. Label its up, right, down and left arrows north, east, south and west. For this tabletop trial the paper rose defines the agreed directions. It can be lined up with an independently known direction outdoors, if desired. Set the rose down and leave it in place. Stop and reset if the rose slides or there is too little space to turn the grid. Reused paper and a spare game piece cost an estimated CZK 0–10.

## 🧪 Compare three grid orientations

Begin each trial at the centre square. Keep the route fixed at two squares east, one north and one west. Predict the landing square first. In the first trial place the top of the grid toward north. Turn the grid clockwise by a quarter turn before each later trial, leaving the rose still. Read the label of the landing square relative to the grid. With rows numbered top to bottom, the landings are D2, B2 and B4. The extra turn in the challenge lands at D4. The same arrows describe the movements across the table in all three trials.

## 📐 Geometry

The [model](scripts/compass_route.py) uses 3 cm cells, a wooden counter and a separate 10 cm paper square with the rose. It measures the cells and verifies the route fits all four orientations, the landing cells match the predicted IDs and the counter footprint fits each cell. The counter measured 1.64 cm across inside a 2.88 cm inked cell. The opening shows the first trial ready to start. Physical assembly, printing and child trials are pending.

## 🔬 Checked science

- The fixed rose is a reference for the four cardinal directions. A route can use those same directions as a map turns. During a walk, aligning map north with north on the ground relates the two frames.[^1] The model uses a paper rose with an agreed direction on the table.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Route by cardinal directions* and revise the trial instructions.
- **v1.1** — Keep the direction reference fixed while turning the grid and resetting the start square.
- **v1.0** — Introduce *Route by cardinal directions* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Finding Your Way with Map and Compass, U.S. Geological Survey, From Here to There. <https://pubs.usgs.gov/fs/2001/0035/report.pdf>. "Most compasses are marked with the four cardinal points—north, east, south, and west" Fetched 2026-12-20.
