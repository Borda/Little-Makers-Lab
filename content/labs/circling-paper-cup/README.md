# 🥤 Road to teddy

## 🔍 Trial design

The child sends a paper cup lying on its side towards a soft toy, then a toilet roll tube, then the same cup with its base on the other side. The guess and the result are lines drawn in the table, so the test needs no reading and no measuring. The toy sits straight ahead and shows at a glance who misses it. The title and the pictures do not say who that is.

A cup needs a rim clearly wider than its base. A cup 8 cm high with a rim 7.8 cm and a base 5.2 cm wide rolls on a circle about 49 cm across at the rim. The turn should show within the first 30 cm, long before the toy at 1 m. The cup may stop after a short way, or slide after a hard push. The card therefore asks for a gentle push and lets the child push again. A smooth floor matters because a carpet stops the light cup. These are design estimates, not measurements. A physical trial must confirm the push, the floor and the size of the turn with a four-year-old.

The second cup and the tape measure serve only the challenges. The older child stands the tube on its end at the start and nudges each cup from it until the cup rolls back towards them, half a circle later. The distance from the tube then compares the two circles. Estimated materials CZK 0–10. Setting up and guessing takes about 5 minutes, the three rolls with repeats about 6 and drawing about 3.

## 📐 Geometry

Run `make model circling-paper-cup` from the repository root. The model measured both ends of the cup and of the tube on the floor. In one turn the rim covers 24.5 cm, the base 16.3 cm and both ends of the tube 14.1 cm. Without sliding, the rim draws a circle 48.6 cm across and the base one of 32.4 cm. The clear floor of 2 × 2 m holds the circle on either side. The model does not simulate rolling, sliding or friction.

The explanation picture unrolls one turn into straight lines at the scale of the cup. It compares their lengths and does not show the path.

## 🔬 Checked science

- A roller with equal ends travels in a straight line.[^1] A tapered one turns towards its small end.[^2]
- In one turn the larger end travels farther than the smaller end, and this makes the path curved.[^3]
- A drinking cup on its side rolls in a circle for this reason.[^4]
- A cone turns towards its small end as well.[^2] The card names an ice cream cone as a familiar cone.

## 📝 Changelog

- **v1.2** — Bring the build closer in the opening picture.
- **v1.1** — Correct the English wording of the supplies and the explanation. Redraw the walkthrough.
- **v1.0** — Introduce *Road to teddy* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [NURail Center and University of Illinois RailTEC, Guidebook for Railway-themed K-12 STEM Outreach, page 23](https://railtec.illinois.edu/wp/wp-content/uploads/NURail-Guidebook-Rail-K-12-STEM-Outreach-ALL-2020-12-23_condensed.pdf): "Roll the cylindrical or equal‐sized wheelset forward. It should travel in a straight line." Fetched 2026-12-24.

[^2]: The same page: "It should travel in a curved path, turning in the direction of the smaller wheel or small end of the taper/cone". Fetched 2026-12-24.

[^3]: The same page: "the larger wheel/end must travel a longer distance than the smaller wheel/end while still moving together. This difference in rolling distance creates a curved path." Fetched 2026-12-24.

[^4]: [Dick, Lautala and Schlake, STEM K-12 Outreach as the Root of Transportation Education, page 7](https://railtec.illinois.edu/wp/wp-content/uploads/Dick-et-al-2019-TRR-Railway-STEM-Outreach-0361198119841564-Final.pdf): "a cup on its side will roll in a circle because of different rolling radii". Fetched 2026-12-24.
