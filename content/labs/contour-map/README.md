# 🗺️ Cardboard contour map

Build a four-level hill, transfer each outline to a common map, then compare the three line pairs on opposite slopes. The child draws all four squares along the lines of one A4 sheet of 5 mm graph paper, so their corners are square without a set square. The child then rounds the corners by counting small squares and joining two marks with an arc, so the stack looks like a hill and its outlines look like the lines on a real map. The middle of every side stays straight, because the steps and the gaps are measured there. The sheet is glued to one piece of flat cardboard, which keeps the height difference consistent. The printed grid stays on the layers, and the child counts it to place each one. When all tests are done, the map sheet goes on a second piece of cardboard and the hill is glued beside its map with the same steps. The result is one stiff board to keep and show. The [Geosciences LibreTexts guide to contour lines](<https://geo.libretexts.org/Learning_Objects/Laboratory/Book%3A_Laboratory_Manual_For_Introductory_Geology_(Deline_Harris_and_Tefend)/03%3A_Topographic_Maps/3.4%3A_Contour_Lines>) explains why closer contours indicate a steeper slope at the same elevation interval. The tabletop model represents continuous slopes with discrete steps.

Work on a flat indoor table. An adult cuts the cardboard, and the child does the drawing, gluing, stacking, tracing and measuring. A sun drawn on the map sheet names the side with the narrow steps, so the text needs no left or right. It stands in the middle of a long edge, so it serves both the map on one half of the sheet and the finished hill on the other. The child marks a guess with a cross before tracing. Plan 35 minutes for a quick child of 12 and 75 minutes for a slow child of 7, all steps included. These are desk estimates. Keep scissors at the work area.

| Part                                       | Quick child of 12 (min) | Slow child of 7 (min) |
| ------------------------------------------ | ----------------------- | --------------------- |
| Draw four squares                          | 5                       | 12                    |
| Round the corners                          | 2                       | 7                     |
| Glue the sheet, an adult cuts              | 8                       | 12                    |
| Draw the sun, stack the hill, mark a guess | 4                       | 9                     |
| Trace four layers                          | 4                       | 11                    |
| Measure six gaps, explain, first challenge | 5                       | 11                    |
| Glue the map and the hill to the board     | 4                       | 8                     |
| Put away                                   | 2                       | 5                     |
| **Total**                                  | **34**                  | **75**                |

The adult cuts about 130 cm of cardboard outline, estimated at 8 minutes or a tenth of the slow child's time. The other challenge and the egg-carton hills need loose layers, so the build asks for them before the gluing. They are not in the times.

## 📐 Geometry and limits

The model uses four squares of 14, 11, 8 and 5 cm with a nominal thickness of 0.4 cm. Their corners are rounded with radii of 5, 4, 3 and 2 cm, which are 10, 8, 6 and 4 small squares. That leaves a straight middle of 4, 3, 2 and 1 cm on each side. Each level steps back by 1 cm by the sun, 2 cm opposite it and 1.5 cm on each of the other sides. The page gives these steps in millimetres to avoid a decimal comma. The squares and 0.5 cm cutting gaps fit on one A4 sheet. The map sheet holds the map on one half and the finished hill on the other. The opening shows the hill on the board beside the outermost line only, because the other lines would answer the question. The last assembly picture shows the complete map, because that stage follows the test. The comparison drawing sets a side view of the hill above the map, with gaps A to C named from outside inward on both sides.

`make model contour-map` measured 2.0 cm left and 1.0 cm right for each line pair, with a 0.4 cm rise and contact between consecutive meshes. The left side is opposite the sun. It also confirmed that the squares fit on one sheet and that the sun fits beside the hill. Neighbouring outlines stay at least 1.0 cm apart all the way round, also at the corners. On the board the finished hill lies 0.5 cm from the outermost line, 0.7 cm from the far edge of the paper and 1 cm from its long edge.

Estimated consumables cost is CZK 0–20 using packaging cardboard and graph paper. Reuse a pencil, ruler, glue and scissors. Physical assembly, printing and child trials are pending.

## 🥚 Egg-carton hills

An optional printable page, *Kopce z plata* (*Egg-carton hills*), turns the map into a landscape of two real hills. An adult cuts two cups from an egg carton and slits the four corners of one. Both cups go upside down. The slit cup's walls are spread until its top is 2 cm high and taped down, and cotton wool fills the four corner gaps. The other cup stays whole. Each is taped to its own piece of graph paper, so it can be turned without the other hill in the way. For tracing, the papers lie side by side with the hills 3 cm apart. The cardboard layers from the card become a height gauge: a pencil lying on layer 1, then on layers 1–3, is slid round each hill to draw two contours at the same heights on both. The pencil sticks out 7 cm past the layer it lies on. A clear sheet on two 5 cm stacks of books holds the tracing, and the child copies every line from straight above with a felt-tip. The sheet then goes on graph paper to measure the gaps, and the child shows the closest lines on the hills.

- Picture 1 shows the egg carton with two cups to cut, then all four corner cuts, also from above. Each cut runs from the rim to the small square, leaving the top intact. The adult symbols cover both scissor operations.
- Picture 2 presses the slit cup by hand to 2 cm.
- Picture 3 tapes each hill to its own graph paper, sets the papers side by side with the hills 3 cm apart and puts one tuft of cotton wool in each corner gap.
- Pictures 4 and 5 identify the loose layers from the card by number. Move the pencil and its support around the fixed hills. Each picture shows one hill, and the hint asks for both.
- Picture 6 shows the clear sheet on 5 cm stacks of books and the 30 cm viewing height.
- Picture 7 sets the ruler's zero on the inner line of one hill and measures out to its other line. The hint asks for this gap on both hills.

The [model](scripts/contour_map.py) builds both hills for the smallest and largest assumed cup, measures their meshes and hides them from the opening render. Gaps run from the foot to the first contour and from the first to the second contour.

| Check                                              | Cup 4.5 / 2.6 / 3.5 cm | Cup 5 / 3.4 / 3 cm |
| -------------------------------------------------- | ---------------------- | ------------------ |
| Contour heights, pencil on 1 and 1–3 layers (cm)   | 0.75, 1.55             | 0.75, 1.55         |
| Whole cup, gaps on the hill (cm)                   | 0.20, 0.22             | 0.20, 0.21         |
| Spread cup, gaps on the hill (cm)                  | 1.13, 1.21             | 0.89, 0.95         |
| Whole cup, gaps traced 30 cm above the sheet (cm)  | 0.14, 0.15             | 0.13, 0.14         |
| Spread cup, gaps traced 30 cm above the sheet (cm) | 0.91, 1.02             | 0.70, 0.79         |
| Spread cup foot width (cm)                         | 8.65                   | 8.15               |
| Cotton-wool gap at each foot corner (cm)           | 2.93                   | 2.23               |
| Landscape width with the 3 cm gap (cm)             | 16.15                  | 16.15              |

Cup sizes are [rim, top, depth] design assumptions, not measurements of local cartons. The contour heights are the cardboard thickness of 0.4 cm per layer plus the radius of a 0.7 cm pencil. Each gap on the spread cup is at least twice the matching gap on the whole cup, both on the hill and as traced, and every traced spread-cup gap is at least 0.5 cm. Both contours stay at least 0.3 cm below each hilltop. Each lower layer can step out 2 cm towards the hill, so a pencil sticking out 7 cm past layer 3 reaches 3 cm past layer 1. That is at least 0.5 cm beyond the deepest contour, 2.34 cm inside the spread-cup foot. The hills fit an A4 sheet of graph paper with 2 cm margins, and the clear sheet rests at least 1 cm above the taller hill. Tracing from 30 cm above shrinks every gap, more at the higher contour, so the traced gaps are smaller than the gaps on the hill.

The model treats the cups as straight-walled square frustums. Real pulp cups have rounded corners, and a bent wall may crack at the hinge or bow. Cotton wool is left out of the contours: the child draws only on the walls and joins each line across the wool on the clear sheet. Traced lines on a whole cup lie about 1.5 mm apart, narrower than a felt-tip line, so they may merge and only the spread-cup gaps can be measured with a ruler. The estimated extra cost is under CZK 50, with the egg carton, felt-tip and clear folder reused and a small pack of cotton wool bought if needed; prices were not checked. The hint opens with the extra supplies, because the card lists only what its own steps use. Print, physical, picture-sequence and child trials of the page are pending.

## 🔬 Checked science

- Each contour line connects points of equal elevation.[^1]
- On a steep slope the contour lines are closely spaced.[^2] The cardboard hill is a model with equal layer heights, so the line spacing shows the steepness of each side.

## 📝 Changelog

- **v5.0** — Turn *Cardboard contour map* into a model to keep. Round the corners of the four layers, then glue the hill beside its map on a second board after the tests. Move the sun to the middle of the long edge, redraw the pictures and give the time as 35–75 minutes.
- **v4.0** — Add a simpler start and a link to *Where the rain runs*. Set the time to 40 minutes instead of 35. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Cardboard contour map* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Egg-carton hills*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Replace inaccessible sources for *Cardboard contour map* and update the supporting notes.
- **v1.1** — Add checked-science sources and rewrite the hill-building steps around numbered layers.
- **v1.0** — Introduce *Cardboard contour map* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 3.4: Contour Lines, Geosciences LibreTexts. <https://geo.libretexts.org/Learning_Objects/Laboratory/Book%3A_Laboratory_Manual_For_Introductory_Geology_(Deline_Harris_and_Tefend)/03%3A_Topographic_Maps/3.4%3A_Contour_Lines>. "each individual contour line connects points of equal elevation." Fetched 2026-12-15.

[^2]: 3.4: Contour Lines, Geosciences LibreTexts. <https://geo.libretexts.org/Learning_Objects/Laboratory/Book%3A_Laboratory_Manual_For_Introductory_Geology_(Deline_Harris_and_Tefend)/03%3A_Topographic_Maps/3.4%3A_Contour_Lines>. "the contour lines representing such a steep slope will be closely spaced on a topographic map." Fetched 2026-12-15.
