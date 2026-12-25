# ✨ Stars at different distances

Ages 7–12, 35–75 minutes. What happens to a pattern of five paper stars hanging in a box theatre when the child moves their head 20 cm to the left or to the right? The child records the colours from left to right in three places and sees which stars swap. The stars stay where they are, so the pattern is a view from one place. The [star brightness](../star-brightness/README.md) lab measures how light spreads with distance, and [pencil parallax](../pencil-parallax/README.md) measures how far one near object appears to jump against a scale. Here five objects at three depths form a pattern, and the question is how the pattern breaks when the viewpoint changes.

## 🧪 Family trial

Use a clear patch of floor indoors, about 1 m by 2 m, because the child lies down. Provide a parcel box with its flaps on, about 40 × 30 × 20 cm, five sheets of different colours about 6 × 6 cm (or white ones coloured in), a strip of paper 3 × 12 cm, thread, 2 m of paper tape, a pencil, coloured pencils, scissors, a skewer and a 30 cm ruler. The opening of the box is its large 40 × 30 cm side. A box 34–50 cm wide, 18–30 cm deep and 20–35 cm high gives the same results.

1. Lay the box on its side with the opening towards the child and let the top flap hang. On top of the box draw lines 4, 10 and 16 cm from the fold of that flap and a dashed line through their middle. Mark yellow 5 cm left and green 5 cm right on line 4, blue in the middle of line 10, red 10 cm left and orange 10 cm right on line 16. Add a cross behind yellow on line 16. The marks are on top, so left and right are the same as in the later view.
2. An adult pushes a skewer down through the five dots and the cross and puts the skewer away. Nobody has a hand inside the box.
3. Cut five 40 cm threads. Wrap one end of each in tape to make a stiff tip, push it down through its hole and pull it out through the opening. Crumple the square of the matching colour around it and tape the ball to the thread.
4. Fold the strip lengthwise and mark it at 6 cm. Stand it beside each star and pull the thread from above until the underside of the star is level with the mark for yellow and green, and with the top end for the others. Tape the thread on top of the box.
5. Raise the top flap and tape it to the box from behind with two strips. Draw a star on its front. Open the side flaps like curtains.
6. Lay the bottom flap on the floor. Tape a 56 cm strip on the floor 30 cm in front of its fold. Mark the middle and spots 20 cm to the left and to the right.
7. The child lies with the chin on the middle mark and writes the colours from the left. Then the child writes a guess for each end mark and checks it.

Expected order from the model: red, yellow, blue, green, orange in the middle; red, yellow, blue, orange, green from 20 cm left; yellow, red, blue, green, orange from 20 cm right. In the plan, green and orange, or yellow and red, line up about 9 cm from the middle. For the oldest group the yellow thread is untaped, pulled down out of its hole and pushed up through the spare hole. The star then stays between red and blue from the right. A build that differs by more than about 2 cm may show something else. A swinging thread moves a star, so wait until it hangs still.

**Time.** 35–75 minutes, a desk estimate for a quick 12-year-old and a slow 7-year-old. It covers the marks (5 and 10), the holes (2 and 3), the stars (9 and 19), the heights (6 and 15), the flap (3 and 6), the floor marks (3 and 6), the three views (5 and 11) and tidying (2 and 4). The adult pierces the holes and stays nearby.

**Why it changes.** When the eye moves, a nearer paper star appears to shift farther across the view than a more distant one, so their left-to-right order can change.[^1] Real constellations are patterns of stars at very different distances seen from Earth.[^2]

**Common idea.** The stars of a constellation look as if they sit close together. The test shows how one pattern can hide different distances.

**Safety.** Small paper balls and thread stay away from children under three.[^4][^6] The child lies on a clear floor with nothing sharp or fragile nearby. Only the adult uses the skewer, from above into the empty box, and puts it away before the child reaches inside.

**Estimated budget.** About CZK 20 for paper, thread and tape, with the box, pencils, scissors, skewer and ruler borrowed or reused. This is a planning estimate with no purchases.

## 📐 Geometry

The [model](scripts/constellation_depth.py) reads [centimetres](dimensions.yaml). Running `make model constellation-depth` checked a box 40 cm wide, 20 cm deep and 30 cm high with 15 cm flaps, its side flaps opened 45° outwards and its top flap raised, and five stars of 1.25 cm radius on vertical threads. Yellow and green hang with their undersides 6 cm above the floor and the others 12 cm. The eye is a point 30 cm in front of the opening and 10 cm above the floor.

| View        | Order, left to right             | Apparent angles across (degrees)  | Smallest gap (degrees) |
| ----------- | -------------------------------- | --------------------------------- | ---------------------- |
| Middle      | red, yellow, blue, green, orange | -12.3, -8.4, 0.0, 8.4, 12.3       | 3.90                   |
| 20 cm left  | red, yellow, blue, orange, green | 12.3, 23.8, 26.6, 33.1, 36.3      | 2.76                   |
| 20 cm right | yellow, red, blue, green, orange | -36.3, -33.1, -26.6, -23.8, -12.3 | 2.76                   |

Each view passed these checks: every sight line clears the side walls and the opened side flaps by at least 0.5 cm and passes under the roof, no two stars overlap in the view, and no star touches a wall, the roof or another star. The same checks passed for all eight combinations of the narrowest and widest, shallowest and deepest, lowest and highest box named above. The longest thread in them needs 31.5 of its 40 cm.

The checks establish static geometry only. Threading by a child, the hold of the tape and of the raised flap, thread swing, light inside the box and how a child holds their head need a physical trial. The eye height of 10 cm is an estimate for a child lying with the chin on the floor. No family results are recorded.

## 🔬 Checked science

- When you move, a closer object shifts more against the background than a farther one (parallax).[^1] The card uses paper stars close to the child. Real stars are far too distant to shift when you move 20 cm.
- A constellation can contain stars at very different distances from Earth, so stars that appear close in the sky can be far apart in space.[^2][^3]
- Strings and cords can strangle young children.[^4] The card keeps threads away from children under 3.
- The parallax of real stars is too small to see with a 20 cm shift in viewpoint. Astronomers use observations made from different points in Earth's orbit.[^5] The model uses nearby paper stars to make the shift visible.
- Products for children under 3 with small parts are a choking hazard.[^6] The card keeps paper balls away from children under 3. Quote read through the fetch tool only, because the site blocks plain downloads.

## 📝 Changelog

- **v4.0** — Turn *Stars at different distances* into a star theatre in a parcel box. Hang the stars through holes in its roof, set their heights with a paper gauge and mark the places from above. Set the time to 35–75 minutes. Redraw the guide in 7 steps.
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
