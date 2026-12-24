# ✨ Stars at different distances

Ages 7–12, about 40 minutes. What happens to a pattern of five hanging paper stars when the child moves their head 20 cm to the left or to the right? The child records the colours from left to right in three places and sees which stars swap. The stars stay where they are, so the pattern is a view from one place. The [star brightness](../star-brightness/README.md) lab measures how light spreads with distance, and [pencil parallax](../pencil-parallax/README.md) measures how far one near object appears to jump against a scale. Here five objects at three depths form a pattern, and the question is how the pattern breaks when the viewpoint changes.

## 🧪 Family trial

Use a clear patch of floor indoors, about 1 m by 2 m, because the child lies down. Provide a 38 × 22 cm piece of corrugated cardboard cut by an adult, four dry toilet roll cores about 10 cm tall, five sheets of different colours about 6 × 6 cm (or white ones coloured in), thread, 2 m of paper tape, a pencil, coloured pencils, scissors and a 30 cm ruler.

1. Work on the underside of the card. Draw lines 4, 10 and 16 cm from one long edge and a dashed line through their middle. With that edge towards the child, mark green 5 cm left and yellow 5 cm right on line 4, blue in the middle of line 10, orange 10 cm left and red 10 cm right on line 16. The colours swap sides when the model is turned over, so red ends up on the left.
2. Cut five 10 cm threads. Crumple each sheet around the end of a thread and tape it.
3. Tape each thread just behind its dot. The free thread is 6 cm on line 4 and 2 cm on the others. No hole is needed.
4. Tape the cores to the ends of lines 4 and 16, flush with the short edges, with two bits of tape each. Turn the model onto its feet.
5. Tape a 56 cm strip on the floor 30 cm in front of the edge with yellow and green. Mark the middle and spots 20 cm to the left and to the right. The child lies with the chin on the middle mark and writes the colours from the left. Then the child writes a guess for each end mark and checks it.

Expected order from the model: red, yellow, blue, green, orange in the middle; red, yellow, blue, orange, green from 20 cm left; yellow, red, blue, green, orange from 20 cm right. In the plan, green and orange, or yellow and red, line up about 9 cm from the middle. With the yellow star moved straight back to line 16, it stays between red and blue from the right. A build that differs by more than about 2 cm may show something else. A sagging card or a swinging thread moves a star.

**Why it changes.** When the eye moves, a nearer paper star appears to shift farther across the view than a more distant one, so their left-to-right order can change.[^1] Real constellations are patterns of stars at very different distances seen from Earth.[^2]

**Common idea.** The stars of a constellation look as if they sit close together. The test shows how one pattern can hide different distances.

**Safety.** Small paper balls and thread stay away from children under three.[^4][^6] The child lies on a clear floor with nothing sharp or fragile nearby. An adult cuts the cardboard. Nothing is pierced.

**Estimated budget.** About CZK 20 for paper, thread and tape, with the cardboard, cores, pencils, scissors and ruler borrowed or reused. This is a planning estimate with no purchases.

## 📐 Geometry

The [model](scripts/constellation_depth.py) reads [centimetres](dimensions.yaml). Running `make model constellation-depth` checked a 38 × 22 cm card at 10 cm, four tubes of 2.2 cm radius 33.6 cm apart across and 12 cm apart in depth, and five stars of 1.25 cm radius on vertical threads. The eye is a point 30 cm in front of the card's front edge and 10 cm above the floor.

| View        | Order, left to right             | Apparent angles across (degrees)  | Smallest gap (degrees) |
| ----------- | -------------------------------- | --------------------------------- | ---------------------- |
| Middle      | red, yellow, blue, green, orange | -12.3, -8.4, 0.0, 8.4, 12.3       | 3.90                   |
| 20 cm left  | red, yellow, blue, orange, green | 12.3, 23.8, 26.6, 33.1, 36.3      | 2.76                   |
| 20 cm right | yellow, red, blue, green, orange | -36.3, -33.1, -26.6, -23.8, -12.3 | 2.76                   |

Each view passed these checks: every sight line clears the four tubes by at least 0.5 cm and passes under the front edge of the card, no two stars overlap in the view, and no star touches a tube, another star or the floor. The stars on line 4 hang with their centres 2.75 cm above the floor and the others 6.75 cm.

The checks establish static geometry only. Card sag, thread swing, how a child holds their head, and completion by a child need a physical trial. The eye height of 10 cm is an estimate for a child lying with the chin on the floor. No family results are recorded.

## 🔬 Checked science

- When you move, a closer object shifts more against the background than a farther one (parallax).[^1] The card uses paper stars close to the child. Real stars are far too distant to shift when you move 20 cm.
- A constellation can contain stars at very different distances from Earth, so stars that appear close in the sky can be far apart in space.[^2][^3]
- Strings and cords can strangle young children.[^4] The card keeps threads away from children under 3.
- The parallax of real stars is too small to see with a 20 cm shift in viewpoint. Astronomers use observations made from different points in Earth's orbit.[^5] The model uses nearby paper stars to make the shift visible.
- Products for children under 3 with small parts are a choking hazard.[^6] The card keeps paper balls away from children under 3. Quote read through the fetch tool only, because the site blocks plain downloads.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Parallax with a pencil*. Set the suggested age to 7–12 instead of 6–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Stars at different distances* and revise the trial instructions.
- Source star distances and the scale of stellar parallax.
- **v1.0** — Introduce *Stars at different distances* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Angles and Parallax: Scientific Measurements, Data, & Error Analysis, section V, University of Texas at Austin. <https://www.as.utexas.edu/astronomy/education/fall01/ast103l/labpdfs/angles.pdf#page=6>. "the more distant an object is, the smaller is its shift, or parallax, when viewed from two different positions." Fetched 2026-12-20.

[^2]: Galactic conjunction, European Space Agency. <https://www.esa.int/media/galactic-conjunction>. "the stars in constellations are at vastly different distances from Earth, and only appear to form patterns" Fetched 2026-12-16.

[^4]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "Parents should never give young children toys with cords, strings, or straps that fit around the neck." Fetched 2026-12-15.

[^6]: Small Parts Ban and Choking Hazard Labeling, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Business--Manufacturing/Business-Education/Business-Guidance/Small-Parts-for-Toys-and-Childrens-Products>. "present a choking, aspiration, or ingestion hazard because of small parts." Fetched 2026-12-15.

[^3]: Discovering the Universe Through the Constellation Orion, NASA Science. <https://science.nasa.gov/universe/stories/quick-reads/discovering-the-universe-through-the-constellation-orion/>. "may look close to each other from our point of view here on Earth, but in space they might be really far apart." Fetched 2026-12-20.

[^5]: 19.2 Surveying the Stars, Astronomy, OpenStax. <https://openstax.org/books/astronomy/pages/19-2-surveying-the-stars>. "As Earth revolves around the Sun, the direction in which we see a nearby star varies with respect to distant stars." Fetched 2026-12-16.
