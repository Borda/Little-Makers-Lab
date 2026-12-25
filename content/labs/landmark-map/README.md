# 🧭 Map by landmarks

The child draws a plan of a campsite or a room from one spot, turns it and lines it up again with two fixed landmarks. The third line then shows how well the plan points to a target. A bench, a signpost and a tent work outdoors. A door, a window and a chair work at home.

Lay an A4 sheet on a table or a smooth floor with a dot in the middle. Choose two landmarks and a target in clearly different directions, each at least 2 m away. At that distance a small slip of the dot hardly changes a direction. The child sights along a ruler laid across the dot and rules one line to each thing without moving the paper. This replaces drawing the directions by eye.

## 🧪 Compare the directions

The table, the landmarks and the target stay in place. Only the starting turn changes: a quarter turn, a half turn and a turn with closed eyes. The child writes a guess for every row before the first turn, + for a hit and – for a miss. The child then lines up the first line, checks the second, and only then looks along the third. If the second line misses its landmark, put the dot back or rule the lines again on the other side of the paper.

Pick a dry, permitted spot away from traffic and water. Check site rules and the forecast first and move indoors if conditions change. Reused paper, a household pencil and a ruler cost an estimated CZK 0–10 in materials.

## 📐 Geometry

The miniature [model](scripts/landmark_map.py) stands for the place and its plan. It uses a 20 × 15 cm ground tile and a 16 × 12 cm plan with the dot in the middle. The measured bearings from the dot are 2.50, 0.55 and −0.63 radians, and each matches its line on the plan at a scale factor of 0.8. The model checks that the features fit their surfaces and stay apart. It then turns the plan by 30° about its dot, as the opening shows it, and measures 1.07 cm between the plan and the tile. Physical assembly, printing and child trials are pending.

## 📚 Sources

- The [East Bay Regional Park District guidebook](https://www.ebparks.org/sites/default/files/2013-trails-challenge-guidebook.pdf#page=5) teaches map orientation by matching visible landmarks. This activity adapts the method to one fixed spot and a third line as the check.
- The weather and permitted-site checks follow the [project's outdoor instructions](../../guide/langs/en.md#-taking-the-workshop-outside).

## 🔬 Checked science

- Turn a map until what you see around you matches what the map shows.[^1] How exactly a sketch plan points to a place depends on how well its lines are drawn.
- Use two landmarks that you can see and that are on the map.[^2] In this lab the first one turns the plan and the second one checks it.

## 📝 Changelog

- **v3.1** — Correct the English wording of the explanation and the troubleshooting. Redraw the walkthrough and building picture 3.
- **v3.0** — Add a simpler start and a link to *Route by cardinal directions*. Redraw the illustrations in the shared style. Add a picture guide of 4 steps and troubleshooting. Revise the question, steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Map by landmarks* and revise the trial instructions.
- Source the landmark alignment procedure.
- **v1.1** — Rewrite the prediction question and turn test steps, and add checked-science sources.
- **v1.0** — Introduce *Map by landmarks* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2013 Trails Challenge Guidebook, Orienting Your Map by Your Surroundings, East Bay Regional Park District. <https://www.ebparks.org/sites/default/files/2013-trails-challenge-guidebook.pdf#page=5>. "Simply turn the map so the position of your surroundings matches the position on the map." Fetched 2026-12-20.

[^2]: Basic Land Navigation, National Wildfire Coordinating Group, p. 111, Table 6-1. <https://www.govinfo.gov/content/pkg/GOVPUB-A13-PURL-gpo249583/pdf/GOVPUB-A13-PURL-gpo249583.pdf#page=112>. "Select two prominent topographical features or landmarks that are visible to you and shown on the map." Fetched 2026-12-16.
