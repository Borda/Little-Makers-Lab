# ✨ Stars at different distances

Ages 6–12 with an adult, about 30 minutes. What happens to a pattern of five hanging paper stars when the child moves their head 20 cm to the left or to the right? The child records the colours from left to right in three places and sees which stars swap. The stars stay where they are, so the pattern is a view from one place. The [star brightness](../star-brightness/README.md) lab measures how light spreads with distance, and [pencil parallax](../pencil-parallax/README.md) measures how far one near object appears to jump against a scale. Here five objects at three depths form a pattern, and the question is how the pattern breaks when the viewpoint changes. The old [constellation box](../constellation-box/README.md) projected a pattern with a torch.

## 🧪 Family trial

Use a clear patch of floor indoors, about 1 m by 1 m. Provide a 38 × 22 cm piece of corrugated cardboard, four dry toilet roll cores about 10 cm tall, five sheets of different colours about 6 × 6 cm, five threads of 15 cm, paper tape, a pencil, scissors and a 30 cm ruler.

1. Draw lines 4, 10 and 16 cm from one long edge. Mark five spots measured from the middle of that edge: red 10 cm left on line 16, yellow 5 cm left on line 4, blue on the middle on line 10, green 5 cm right on line 4 and orange 10 cm right on line 16. An adult pokes a hole at each spot over a pad.
2. Stand the cores at the corners of a 33 × 10 cm rectangle, the front pair 6 cm and the back pair 16 cm from the drawn edge, and lay the card on them with that edge towards the child.
3. Crumple each sheet around the end of a thread. Thread it up through its hole. Stars on line 4 hang 6 cm below the card, the others 2 cm. Tape the thread on top.
4. Tape a strip on the floor 30 cm in front of the card. Mark the middle and spots 20 cm to the left and to the right. The child lies with the chin on the middle mark, predicts, and writes the colours from the left. Then the same from the left mark and from the right mark.

Expected order from the model: red, yellow, blue, green, orange in the middle; red, yellow, blue, orange, green from 20 cm left; yellow, red, blue, green, orange from 20 cm right. The card text names these swaps, so a build that differs by more than about 2 cm may show something else. Repeat each place before drawing conclusions. A sagging card or a swinging thread moves a star.

**Why it changes.** When the eye moves, a nearer paper star appears to shift farther across the view than a more distant one, so their left-to-right order can change.[^1] Real constellations are patterns of stars at very different distances seen from Earth.[^2]

**Common idea.** Many children think the stars of a constellation sit close together. The test lets them see otherwise.

**Safety.** Small paper balls and thread stay away from children under three. The child lies on a clear floor with nothing sharp or fragile nearby. The adult pokes the holes on a pad. The string guidance at the [CPSC strings and straps page](https://www.cpsc.gov/safety-education/safety-guides/toys/strings-and-straps-toys-can-strangle-young-children) (also cited in the balloon rocket lab) applies to the short threads.

**Estimated budget.** About CZK 20 for paper, thread and tape, with the cardboard, cores, pencil, scissors and ruler borrowed or reused. This is a planning estimate with no purchases.

## 📐 Geometry

The [model](scripts/constellation_depth.py) reads [centimetres](dimensions.yaml). Running `make model constellation-depth` checked a 38 × 22 cm card at 10 cm, four tubes of 2.2 cm radius 33 cm apart across and 10 cm apart in depth, and five stars of 1.25 cm radius on vertical threads. The eye is a point 30 cm in front of the card's front edge and 8 cm above the floor.

| View        | Order, left to right             | Apparent angles across (degrees)  | Smallest gap (degrees) |
| ----------- | -------------------------------- | --------------------------------- | ---------------------- |
| Middle      | red, yellow, blue, green, orange | -12.3, -8.4, 0.0, 8.4, 12.3       | 3.90                   |
| 20 cm left  | red, yellow, blue, orange, green | 12.3, 23.8, 26.6, 33.1, 36.3      | 2.76                   |
| 20 cm right | yellow, red, blue, green, orange | -36.3, -33.1, -26.6, -23.8, -12.3 | 2.76                   |

Each view passed these checks: every sight line clears the four tubes by at least 0.5 cm, the card does not hide a star, no two stars overlap in the view, and no star touches a tube, another star or the floor. The stars on line 4 hang with their centres 2.75 cm above the floor and the others 6.75 cm.

The checks establish static geometry only. Card sag, thread swing, how a child holds their head, and completion by a child need a physical trial. The eye height of 8 cm is an estimate for a child lying with the chin on the floor. No family results are recorded.

## 🔬 Checked science

- When you move, a closer object shifts more against the background than a farther one (parallax).[^1] The card uses paper stars close to the child. Real stars are far too distant to shift when you move 20 cm.
- A constellation can contain stars at very different distances from Earth, so stars that appear close in the sky can be far apart in space.[^2][^3]
- Strings and cords can strangle young children.[^4] The card keeps threads away from children under 3.
- The parallax of real stars is too small to see with a 20 cm shift in viewpoint. Astronomers use observations made from different points in Earth's orbit.[^5] The model uses nearby paper stars to make the shift visible.
- Products for children under 3 with small parts are a choking hazard.[^6] The card keeps paper balls away from children under 3. Quote read through the fetch tool only, because the site blocks plain downloads.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Stars at different distances* and revise the trial instructions.
- Source star distances and the scale of stellar parallax.
- **v1.0** — Introduce *Stars at different distances* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Angles and Parallax: Scientific Measurements, Data, & Error Analysis, section V, University of Texas at Austin. <https://www.as.utexas.edu/astronomy/education/fall01/ast103l/labpdfs/angles.pdf#page=6>. "the more distant an object is, the smaller is its shift, or parallax, when viewed from two different positions." Fetched 2026-12-20.

[^2]: Galactic conjunction, European Space Agency. <https://www.esa.int/media/galactic-conjunction>. "the stars in constellations are at vastly different distances from Earth, and only appear to form patterns" Fetched 2026-12-16.

[^3]: Discovering the Universe Through the Constellation Orion, NASA Science. <https://science.nasa.gov/universe/stories/quick-reads/discovering-the-universe-through-the-constellation-orion/>. "may look close to each other from our point of view here on Earth, but in space they might be really far apart." Fetched 2026-12-20.

[^4]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "Parents should never give young children toys with cords, strings, or straps that fit around the neck." Fetched 2026-12-15.

[^5]: 19.2 Surveying the Stars, Astronomy, OpenStax. <https://openstax.org/books/astronomy/pages/19-2-surveying-the-stars>. "As Earth revolves around the Sun, the direction in which we see a nearby star varies with respect to distant stars." Fetched 2026-12-16.

[^6]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "present a choking, aspiration, or ingestion hazard because of small parts." Fetched 2026-12-15.
