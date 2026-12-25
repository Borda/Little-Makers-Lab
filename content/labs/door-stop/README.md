# 🚪 Adjustable doorstop

Cut a door into a cereal box, stand the box up as a house and find which stop position lets a flat robot in. The door is a flap of the front wall. Two cuts free its right and upper edges, and the uncut left edge folds as the hinge. The wall right of the doorway is the post. The printed template gives the floor plan, so nobody has to draw parallel lines, a robot exactly 5 cm wide and a square that becomes the window. Keep the same door, hinge and robot for all three trials. Hold a 2 cm cube with its corner on the 5, 8 or 11 cm dot and open the door until it touches that corner. Measure straight from the near corner of the post to the end of the door. Lead the robot through broad side first, because a flat robot turned sideways fits any gap.

Fold the door once right over onto the front wall. The fold then rests partly open and leans the door lightly on the cube, so one hand can hold the cube while the other measures. Stop opening as soon as the door touches the cube. Work indoors on a table and keep the cube and glue away from toddlers. The experiment uses only the card door. When the child looks for a doorstop at home, keep fingers out of the gap of the real door.

Cereal-box card lets a child of 7 cut the flaps, the door and the robot alone. The open end stays free of walls, so both cuts start at an edge and nobody has to pierce the box. Allow CZK 0–10 for the reused box, paper and tape. Borrow scissors, glue, a ruler and one 2 cm cube. The front of the box needs at least 17 × 17 cm, which leaves 2 cm of wall for the post. The fourth construction step has a route without a printer. An estimated 30 minutes suit a quick child of 12 and 60 minutes a slow child of 7, with all three trials and tidying up.

## 📐 Model

The [scene](scripts/door_stop.py) measures a 12 × 7 cm leaf with a single vertical hinge axis in the front of a 19 × 6.5 × 20 cm box. The hinge lies 3 cm from the left edge and the post is 4 cm wide.

| Stop dot (cm) | Contact from the hinge (cm) | Passage beside the post (cm) | 5 cm robot   |
| ------------- | --------------------------- | ---------------------------- | ------------ |
| 5             | 6.40                        | 7.94                         | fits         |
| 8             | 8.94                        | 5.51                         | just fits    |
| 11            | 11.70                       | 4.16                         | does not fit |

The render shows the 8 cm setup. The Blender scene checks first corner contact, vertical overlap, the match of the door with its doorway, the passage and the room for the robot inside the house. Card stiffness, the rest position of the folded hinge, rubbing of the door on the floor, the actual passage of the robot, print quality and child-led use need a physical trial. The 8 cm trial leaves about 5 mm to spare, so a skewed fold can change its outcome. At the 11 cm dot the door touches the cube only 3 mm from its free edge, so the construction page asks for a slow opening.

A passage of 6 cm needs a stop about 7.2 cm from the hinge.

## 🔬 Checked science

- The position of the door's free end follows from the sides of a right triangle (door length, offset and the cube corner), which is what the contacts and passages in the model use.[^1] The model treats the door as a rigid leaf with a perfect hinge, so real card and a folded hinge give slightly different passages.

## 📝 Changelog

- **v4.0** — Cut the door of *Adjustable doorstop* into a cereal box that stands as a house. The uncut edge is now the hinge and the wall beside the doorway is the post, so one cube is enough. Turn the calibration square into a window. Extend the picture guide to 8 steps, redraw the pictures and the template and add a remedy for a door that springs back. Set the time to 30–60 minutes.
- **v3.0** — Add a simpler start and a link to *Bottle cap opener*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Adjustable doorstop* and revise the trial instructions.
- **v1.1** — Add checked-science sources behind the trigonometry claim.
- **v1.0** — Introduce *Adjustable doorstop* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Right Triangle Trigonometry (section 7.2), Algebra and Trigonometry 2e, OpenStax. <https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry>. "The opposite side is the side across from the angle" Fetched 2026-12-15.
