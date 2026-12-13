# 🏠 Builder’s plumb line

Ages 7–12 with an adult. Allow an estimated 20 minutes for this indoor card. The box represents a rigid house. Where the [braced frame](../triangle-brace/README.md) changes shape, this house tilts as a unit. The child uses the direction of gravity to decide which way the roof leans.

## 🧪 Family trial

Use a flat table away from draughts. Choose a closed, square-cornered cardboard box with a 20 × 15 cm front. Seat the straw firmly under two strips of tape. Leave 4 cm projecting to the right. Ask an adult to tie the thread securely near the tip and make a second knot 11 cm below the straw. Pinch a 2 cm ball of modelling clay around that lower knot.

1. Predict how the gap just above the ball will compare with the gap at the top corner in each position.
2. Start with the box on the table. Slide a 2 cm thick book 2 cm under the left side, then move it to the same depth under the right. Keep the straw, thread, clay and viewpoint unchanged.
3. Wait for the thread to hang still and look straight at the front. Record wider, same or narrower for the lower gap. For a numerical comparison, hold a ruler horizontally near each gap without touching the thread.
4. Stop if anything slips or the ball touches a surface. Reset and repeat the affected trial. For the extension use a book 1 cm thick at the same overlap.

The [FAO surveying guide, section 4.8](https://www.fao.org/fishery/static/FAO_Training/FAO_Training/General/x6707e/x6707e04.htm) describes checking a wall by comparing two distances from a freely hanging line. This version substitutes soft clay for a metal weight and shifts a book under a model house. [NOAA’s explanation of gravity](https://geodesy.noaa.gov/PUBS_LIB/basgeo.pdf#page=18) illustrates the vertical reference.

Follow the [CPSC guidance on small balls and strings](https://www.cpsc.gov/Safety-Education/Safety-Education-Materials). Keep the ball and thread out of reach of babies and toddlers and put them away immediately afterwards. Use age-appropriate modelling clay.

**Budget estimate.** Allow CZK 0–30 for the small amounts of tape, clay, thread and a straw, assuming a reused box. Borrow a pencil, a ruler and the books at no cost. These are planning estimates, with no price survey or purchases recorded.

## 📐 Geometry

The [model](scripts/plumb_line.py) uses the [dimensions](dimensions.yaml) in centimetres. The box is 8 cm deep. The support contacts its base 18 cm from the opposite corner. The straw extends 4 cm past the right edge along the roof. The model measures horizontal gaps at the roof corner and just above the ball, 10 cm below the suspension point. For a tilted roof the horizontal projection of the overhang is slightly shorter than 4 cm.

`make model plumb-line` checked table and book contact, straw placement, thread length, knot position and clay clearance in all five static positions. The saved scene shows the upright reference.

| Support     | Top gap (cm) | Lower gap (cm) | Clay clearance from wall (cm) |
| ----------- | -----------: | -------------: | ----------------------------: |
| None        |         4.00 |           4.00 |                          3.00 |
| Left, 2 cm  |         3.98 |           5.14 |                          4.23 |
| Right, 2 cm |         3.98 |           2.91 |                          1.78 |
| Left, 1 cm  |         3.99 |           4.56 |                          3.61 |
| Right, 1 cm |         3.99 |           3.45 |                          2.39 |

The mesh assumes straight edges, a knot at the straw tip and a stationary thread. A knot tied slightly inboard shifts both gaps. Tape grip, straw bending, knot retention, settling time and child readability need a family trial. No physical build, motion simulation or child trial is recorded.

## 📝 Changelog

- **v1.0** — Introduce *Builder’s plumb line* with Czech and English instructions, printable illustrations and a 3D assembly model.
