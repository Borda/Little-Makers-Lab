# 📦 Box chassis

The child builds a car with two identical fixed axles, tests it with four big wheels, swaps the left rear wheel for a smaller one and then turns the whole rear axle round. The course, the load and the front axle stay the same in all three settings. The first run shows whether the chassis rolls straight, which the rubber band car needs. The two later runs should mirror each other.

[Rocking axle](../rocking-axle/) lets one axle tilt to keep four wheels down. This chassis has no pivot, so one front wheel may hang above the floor when the rear wheels differ. [Wheels in a bend](../cornering-wheels/) keeps the radii equal and compares turns on a guided arc.

## 📐 Geometry

`make model box-chassis` checks the assembled car.

| Rear wheels | Body roll (°) | Lifted front wheel (mm) | Ideal rear axle arc, radius (cm) |
| ----------- | ------------- | ----------------------- | -------------------------------- |
| Matching    | 0             | 0                       | straight                         |
| Small left  | 1.72          | 3                       | 95                               |
| Small right | 1.72          | 3                       | 95                               |

- The big wheels are 6 cm across and the small one 54 mm. One turn covers 18.85 cm and 16.96 cm. The card rounds these to 19 cm and 17 cm.
- The wheels sit 10 cm apart, measured between their centres, on axles 10 cm apart. A gap of 3 mm separates each wheel from its straw.
- The printed strip is 4 cm wide, half the width of the box, so its inner edge marks the centre line.

## 🪙 Why the coins sit at the back

This is a design estimate, not a measurement. The front wheels cannot steer, so they must scrape sideways before the car can turn. The rear wheels must slip instead if it goes straight. With equal friction, turning wins only when the rear axle carries a little more than twice the load of the front axle. The empty car weighs roughly 25 g and shares its weight evenly. Eight coins of about 5 g above the rear axle put about four times as much load there. Moving them forward for the challenge should reduce the offset. The card asks the child to find out and does not state the result.

A family trial must confirm that the car reaches the 30 cm line, that the offset clearly exceeds the spread of repeated runs and that taped wheels do not slip on the skewer.

## 🔬 Checked science

- A bigger wheel covers more floor in one turn. Its circumference grows with its diameter, and rolling without sliding lays that circumference on the ground.[^1][^2]
- Wheels on one line that cover the ground at the same speed go straight. When their speeds differ, both must circle one point on the line of the axle, so the path bends towards the slower wheel. Here one shared axle gives both wheels the same turns, so the small wheel is the slower one.[^3]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Rubber band car*. Set the time to 60 minutes instead of 45. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Wheels and chassis base* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Box chassis* and revise the trial instructions.
- **v1.0** — Introduce *Box chassis* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Contemporary Mathematics, §10.4 Polygons, Perimeter, and Circumference, OpenStax. <https://openstax.org/books/contemporary-mathematics/pages/10-4-polygons-perimeter-and-circumference>. “Because this ratio is constant, our formula is accurate for any size circle.” Fetched 2026-12-20.

[^2]: University Physics Volume 1, §11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. “As the wheel rolls from point A to point B, its outer surface maps onto the ground by exactly the distance travelled”. Fetched 2026-12-20.

[^3]: CS W4733 Notes, Differential Drive Robots, Columbia University. <https://www.cs.columbia.edu/~allen/F17/NOTES/icckinematics.pdf>. “the robot must rotate about a point that lies along their common left and right wheel axis.” Fetched 2026-12-23.
