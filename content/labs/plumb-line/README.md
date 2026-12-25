# 🏠 Builder’s plumb line

Ages 7–12. An adult helps with the knot only when asked. Allow an estimated 20 minutes for this indoor card. The box represents a rigid house. Where the [braced frame](../triangle-brace/README.md) changes shape, this house tilts as a unit. The child uses the direction of gravity to decide which way the roof leans.

## 🧪 Family trial

Use a flat table away from draughts. Choose a closed, square-cornered cardboard box with a 20 × 15 cm front. Mark the lower edge of the front 2 cm from each corner, so the child can see how far the book goes in. Seat the straw firmly under two strips of tape. Leave 4 cm projecting to the right. Tie the 20 cm thread to the tip with two simple knots and tape over them, so the knot cannot slide. Wrap modelling clay round the thread 11 cm below the straw, fold the loose end up inside and shape a 2 cm ball. The fold holds the ball, so no second knot is needed.

1. Predict how the gap just above the ball will compare with the gap at the top corner in each position.
2. Start with the box on the table. Slide a 2 cm thick book under the left side up to the pencil mark, then move it to the same depth under the right. Keep the straw, thread, clay and viewpoint unchanged.
3. Wait for the thread to hang still and look straight at the front. Record wider, same or narrower for the lower gap. For a numerical comparison, hold a ruler horizontally near each gap without touching the thread.
4. Stop if anything slips or the ball touches a surface. Reset and repeat the affected trial. For the extension use a book 1 cm thick at the same overlap.

The [FAO surveying guide, section 4.8](https://www.fao.org/fishery/static/FAO_Training/FAO_Training/General/x6707e/x6707e04.htm) describes checking a wall by comparing two distances from a freely hanging line. This version substitutes soft clay for a metal weight and shifts a book under a model house. [NOAA’s explanation of gravity](https://geodesy.noaa.gov/PUBS_LIB/basgeo.pdf#page=18) illustrates the vertical reference.

The construction pages show each joint, the slide to the mark and the ruler position. Two troubleshooting pictures cover a thread that is too long and a knot that slid to the wall. The child chooses which side to prop first and can carry the thread and ball to a door frame afterwards.

Follow the [CPSC guidance on small balls and strings](https://www.cpsc.gov/Safety-Education/Safety-Education-Materials). Keep the ball and thread out of reach of babies and toddlers and put them away immediately afterwards. Use age-appropriate modelling clay.

**Budget estimate.** Allow CZK 0–30 for the small amounts of tape, clay, thread and a straw, assuming a reused box. Borrow a pencil, a ruler and the books at no cost. These are planning estimates, with no price survey or purchases recorded.

## 📐 Geometry

The [model](scripts/plumb_line.py) uses the [dimensions](dimensions.yaml) in centimetres. The box is 8 cm deep. The support contacts its base 18 cm from the opposite corner. The straw extends 4 cm past the right edge along the roof. The model measures horizontal gaps at the roof corner and just above the ball, 10 cm below the suspension point. For a tilted roof the horizontal projection of the overhang is slightly shorter than 4 cm.

`make model plumb-line` checked table and book contact, straw placement, thread length, the fold inside the clay and clay clearance in all five static positions. The saved scene shows the upright reference.

| Support     | Top gap (cm) | Lower gap (cm) | Clay clearance from wall (cm) |
| ----------- | -----------: | -------------: | ----------------------------: |
| None        |         4.00 |           4.00 |                          3.00 |
| Left, 2 cm  |         3.98 |           5.14 |                          4.23 |
| Right, 2 cm |         3.98 |           2.91 |                          1.78 |
| Left, 1 cm  |         3.99 |           4.56 |                          3.61 |
| Right, 1 cm |         3.99 |           3.45 |                          2.39 |

The mesh assumes straight edges, a knot at the straw tip and a stationary thread. A knot tied slightly inboard shifts both gaps. Tape grip, straw bending, knot retention, clay grip on the folded thread, settling time and child readability need a family trial. No physical build, motion simulation or child trial is recorded.

## 🔬 Checked science

- A plumb weight that hangs freely and stands still pulls its line vertical, and gravity makes objects fall vertically.[^1]
- Builders and surveyors use the plumb line to check that walls are straight.[^2]
- A wider gap at the bottom means the roof leans right and a narrower gap means it leans left: this is the card's own geometry from the model table above, not a sourced claim.
- U.S. toy safety rules ban balls 44.4 mm across or smaller when intended for children under 3.[^3] Long toy cords can wrap around a young child's neck.[^4] Keep the small clay ball and thread away from toddlers during this activity.

## 📝 Changelog

- **v3.1** — Clarify the explanation.
- **v3.0** — Add a simpler start and a link to *Staggered brickwork*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Builder’s plumb line* and revise the trial instructions.
- Source toy-ball and cord precautions.
- **v1.1** — Add checked-science sources and a bricklayer note to the reason text.
- **v1.0** — Introduce *Builder’s plumb line* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Measuring Vertical Angles And Slopes, section 4, Food and Agriculture Organization of the United Nations. <https://www.fao.org/fishery/static/FAO_Training/FAO_Training/General/x6707e/x6707e04.htm>. "When the plumb hangs freely without moving, the line is vertical." Fetched 2026-12-15.

[^2]: NOAA Reprint of Basic Geodesy, National Oceanic and Atmospheric Administration. <https://geodesy.noaa.gov/PUBS_LIB/basgeo.pdf>. "We use either the plumb line or the level to determine them, for instance, to secure straight walls, horizontal floors" Fetched 2026-12-15.

[^3]: Child Safety Protection Act Fact Sheet, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/282.pdf>. "Any ball with a diameter of 1.75 inches (44.4mm) or less that is intended for use by children younger than 3 years of age is banned." Fetched 2026-12-15.

[^4]: For Kids’ Sake: Think Toy Safety, Cords And Strings, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf#page=2>. "Toys with long strings or cords are dangerous for infants and very young children." Fetched 2026-12-16.
