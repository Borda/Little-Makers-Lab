# 🚪 Adjustable doorstop

Build a thin-card tabletop door between a box and a post, then find which stop position lets a flat robot through. The printed template gives the floor plan, so nobody has to draw parallel lines, and a robot exactly 5 cm wide. Keep the same door, hinge and robot for all three trials. Hold a 2 cm cube with its corner on the 5, 8 or 11 cm dot and open the door until it touches that corner. Measure straight from the near corner of the post to the end of the door. Lead the robot through broad side first, because a flat robot turned sideways fits any gap.

Stop opening as soon as the door touches the cube. Press the tape down again if the hinge loosens. Work indoors on a table and keep the cubes and glue away from toddlers. Thin card, such as a cereal box, lets a child of 7 cut the door and the robot alone. Allow CZK 0–10 for reused card, paper and tape. Borrow scissors, glue, a ruler, a small box at least 7 cm tall and two 2 cm cubes. The template page has a route without a printer in the first construction step.

## 📐 Model

The [scene](scripts/door_stop.py) measures a 12 × 7 cm leaf with a single vertical hinge axis. The post stands 2 mm beyond the closed door.

| Stop dot (cm) | Contact from the hinge (cm) | Passage beside the post (cm) | 5 cm robot   |
| ------------- | --------------------------- | ---------------------------- | ------------ |
| 5             | 6.40                        | 8.01                         | fits         |
| 8             | 8.94                        | 5.56                         | just fits    |
| 11            | 11.70                       | 4.20                         | does not fit |

The render shows the 8 cm setup. The Blender scene checks first corner contact, vertical overlap, clearance of the closed door from the post and the passage. Card stiffness, tape hinge slop, the actual passage of the robot, print quality and child-led use need a physical trial. The 8 cm trial leaves about 5 mm to spare, so a loose hinge can change its outcome. At the 11 cm dot the door touches the cube only 3 mm from its free edge, so the construction page asks for a slow opening.

A passage of 6 cm needs a stop about 7 cm from the hinge.

## 🔬 Checked science

- The position of the door's free end follows from the sides of a right triangle (door length, offset and the cube corner), which is what the contacts and passages in the model use.[^1] The model treats the door as a rigid leaf with a perfect hinge, so real card and tape hinges give slightly different passages.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Bottle cap opener*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Adjustable doorstop* and revise the trial instructions.
- **v1.1** — Add checked-science sources behind the trigonometry claim.
- **v1.0** — Introduce *Adjustable doorstop* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Right Triangle Trigonometry (section 7.2), Algebra and Trigonometry 2e, OpenStax. <https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry>. "The opposite side is the side across from the angle" Fetched 2026-12-15.
