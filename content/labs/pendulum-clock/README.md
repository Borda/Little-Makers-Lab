# 🕒 Timing a pendulum

Ages 7–12 with an adult. Allow an estimated 20 minutes indoors. The [plumb line](../plumb-line/README.md) shows the vertical once the clay stops moving. Here the child uses a repeating motion to measure time. How long do ten full swings take when the string gets shorter?

## 🧪 Family trial

Use a sturdy table with clear space below the edge. An adult holds a dry chopping board with 5 cm projecting and times each run. Keep the cord away from necks and store the clay and string out of reach of babies and toddlers. See the [CPSC guidance on small parts and cords](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf#page=2).

1. Tie an end knot in 40 cm of thin, light, non-stretch string. Press a 3 cm ball of soft modelling clay around the knot. Tape the string across the top of the board right at the projecting edge. Measure down from this pivot to the centre of the clay. Predict all three times in seconds.
2. With a 30 cm drop, move the ball 3 cm left from rest, parallel to the table edge. Move the ruler clear. Release without pushing and start the watch together. Count zero at release and one on the first return to the left. Stop on the tenth left turn, even if the arc has narrowed.
3. Record the time. Reattach the same string with fresh tape at 20 cm and then 10 cm. Move the ball 2 cm and 1 cm left respectively. Keep the ball, angle, timer and counting rule unchanged. Compare the times with the guesses. For the extension, predict half the measured time and check it over five returns at the same length.
4. Stop if anything slips, touches a surface or starts circling. Check the knot, tape, board and clear space before repeating a run. If the motion fades before ten returns, leave the time blank. Do not push the ball to keep it moving.

[OpenStax, The Simple Pendulum](https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum) explains the restoring component of gravity and the dependence of the period on length. The offsets here are one tenth of the length to keep the starting angle near 5.7°. Timing ten returns follows the Bates College pendulum experiment.[^5] This version substitutes soft clay and a taped pivot for laboratory equipment.

**Budget estimate.** Allow CZK 0–30 for the string, tape and clay used. Reuse a table, board, ruler and pencil. Borrow a stopwatch or read elapsed seconds on an ordinary clock, allowing for coarser timing. No purchases or price survey recorded.

## 📐 Geometry

The [Blender model](scripts/pendulum_clock.py) uses [centimetres](dimensions.yaml). The 23 × 30 cm board is 1.6 cm thick. The string runs over the top lip under a strip of tape. The model reserves 3 cm of string for the knot and shows the 20 cm trial at rest.

`make model pendulum-clock` checked support contact, 5 cm overhang, tape placement, string reach, knot centring and clearance at rest and at both ends of each arc. The measured clearance is from the back of the clay to the vertical plane of the table edge.

| Pivot to centre (cm) | Horizontal offset each way (cm) | Table clearance (cm) |
| -------------------: | ------------------------------: | -------------------: |
|                   30 |                               3 |                 3.58 |
|                   20 |                               2 |                 3.58 |
|                   10 |                               1 |                 3.58 |

The static checks assume a fixed pivot and a centred knot. Tape grip, clay retention, friction at the edge, visibility of the last turn and timing accuracy need a family trial. No motion simulation, physical build or child trial is recorded.

## 🔬 Checked science

- The time of one swing of a simple pendulum depends on its length and on gravity, not on the mass.[^1] For a shorter string the time is shorter: with the standard formula and g = 9.81 m/s², ten swings take about 11.0 s at 30 cm, 9.0 s at 20 cm and 6.3 s at 10 cm. These numbers are our own arithmetic. A clay ball on a taped string is not an ideal point mass on a weightless string, so real times come out a little longer.
- For small starting angles the swing time hardly depends on how far the ball is pulled back.[^2] The card's offsets (3, 2 and 1 cm on 30, 20 and 10 cm) all give an angle of about 5.7°, well inside the range the source gives.
- At the same angle the pull-back force from gravity is the same on a long and a short string, so the shorter one covers a shorter path.[^3] The source gives the force as depending on the angle and the mass, with no length in it; the "shorter path" part is our own reading.
- Long strings and cords are a strangulation hazard for infants and very young children.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Timing a pendulum* and revise the trial instructions.
- **v1.1** — Cite the Bates College procedure for timing multiple swings.
- **v1.1** — Replace inaccessible sources for *Timing a pendulum* and update the supporting notes.
- **v1.1** — Add checked-science sources with computed swing times for each string length.
- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *Timing a pendulum* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Lab I - The Simple Pendulum, Bates College, Procedure. <https://abacus.bates.edu/~jsmedley/phys228/pendulum.htm>. "the time it takes for 10 complete cycles of the pendulum's motion at some fixed length." Fetched 2026-12-20.

[^1]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "The only things that affect the period of a simple pendulum are its length and the acceleration due to gravity." Fetched 2026-12-15.

[^2]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "for a pendulum is nearly independent of amplitude." Fetched 2026-12-15.

[^3]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "a net restoring force back toward the equilibrium position." Fetched 2026-12-15.

[^4]: For Kids' Sake: Think Toy Safety, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf>. "Toys with long strings or cords are dangerous for infants and very young children." Fetched 2026-12-15.
