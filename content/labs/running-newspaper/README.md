# 🧪 Running newspaper

## 🔍 Trial design

The child presses one newspaper sheet to the tummy, moves five steps, opens both arms and goes on to a soft toy. Only the speed changes, a slow walk and then a run. The result can be read after stopping, because the sheet either reached the toy or lies on the way, so the child looks ahead while running.

An estimate made before any trial suggests a clear difference. Newsprint of about 45 g/m² weighs 0.44 N for each square metre. With an assumed grip of 0.3–0.35 between paper and cotton and an air push of 0.6–0.8 of ½ρv², the sheet should stay up from about 1.6–2.0 m/s. A slow walk is near 1 m/s and a young child's run is assumed to be 2.5 m/s or more. Weight and air push grow together with the area, so the size of the sheet matters little. Each fold in half doubles the weight behind the same area and raises the needed speed about 1.4 times, which gives the older children a limit to find. Copy paper of 80 g/m² needs about 2.1–2.7 m/s and is therefore not offered. These figures are design estimates, not measurements. A physical trial with a four-year-old must confirm them, together with the five steps for gathering speed.

The sheet is held sideways. Its lower edge then ends at 46 cm on a child 105 cm tall and stays clear of the knees. A slippery jacket could let the sheet slide, so the card asks for a cotton T-shirt. Wind would add its own push, so the card asks for a day or a place without it. Estimated consumables CZK 0. The set-up takes about 4 minutes, the walk and the two runs with drawing about 5. The second run repeats the first, because one run can fail by chance.

## 📐 Geometry

Run `make model running-newspaper` from the repository root. The model checks the sheet below the chin and shoulders and above the knees of a child 105 cm tall, contact of the sheet with the tummy and of both palms with the sheet, and wings wider than the body. It also checks at least 4 m of track after the arms open and 2 m free past the toy. The track is 840 cm long with 210 cm free behind it.

## 🔬 Checked science

- Air pushes on the sheet only while the child moves against it,[^1] and the push points against the movement.[^2]
- The push grows with speed,[^3] so a slow walk gives little of it. The same page describes the push on a moving hand.[^4]
- Surfaces pressed together harder are harder to slide,[^5] so the pressed sheet does not slip down.
- Unable to verify: no allowed source was found that describes this newspaper run itself. The result rests on the estimate above and on the three effects.

## 📝 Changelog

- **v1.2** — Move the book closer to the wall and bring both closer in the opening picture.
- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Running newspaper* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [NASA Glenn Research Center, What is drag?](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/what-is-drag/): "There must be motion between the object and the fluid. If there is no motion, there is no drag." Fetched 2026-12-24.

[^2]: [OpenStax, College Physics 2e, 5.2 Drag Forces](https://openstax.org/books/college-physics-2e/pages/5-2-drag-forces): "Like friction, the drag force always opposes the motion of an object." Fetched 2026-12-24.

[^3]: [NASA Glenn Research Center, Falling object with air resistance](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/falling-object-with-air-resistance/): "The drag force depends on the square of the velocity." Fetched 2026-12-24.

[^4]: [OpenStax, College Physics 2e, 5.2 Drag Forces](https://openstax.org/books/college-physics-2e/pages/5-2-drag-forces): "The faster you move your hand, the harder it is to move." Fetched 2026-12-24.

[^5]: [OpenStax, Physics, 5.4 Inclined Planes](https://openstax.org/books/physics/pages/5-4-inclined-planes): "The harder the surfaces are pushed together (such as if another box is placed on the crate), the more force is needed to move them." Fetched 2026-12-24.
