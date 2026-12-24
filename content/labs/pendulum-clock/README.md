# 🕒 Timing a pendulum

Ages 7–12. The child builds, releases, counts and times alone. An adult only tests that the weighted board holds. Allow an estimated 20 minutes indoors. The [plumb line](../plumb-line/README.md) shows the vertical once the clay stops moving. Here the child uses a repeating motion to measure time. How long do ten full swings take when the string gets shorter?

## 🧪 Family trial

Use a sturdy table with clear space below the edge. Two books of the same size weigh down a dry chopping board with 5 cm projecting. They lie above the table with a 2 cm gap for the string. Keep the cord away from necks and store the clay and string out of reach of babies and toddlers. See the [CPSC guidance on small parts and cords](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf#page=2).

1. Tie an end knot in 40 cm of thin, light, non-stretch string. Press a 3 cm ball of soft modelling clay around the knot. Lay the string along a ruler and mark 10, 20 and 30 cm from the centre of the clay with a felt-tip pen, because pencil hardly shows on string. Put the 30 cm mark on the upper edge of the board and tape the string on top. Predict all three times in seconds.
2. Hold the string just above the ball. Move the ball 3 cm, one ball width, from rest and parallel to the table edge. Release without pushing and start the watch with the other hand. Count zero at release and one on the first return to the side of release. Stop on the tenth return, even if the arc has narrowed.
3. Record the time. Reattach the same string with fresh tape at the 20 cm and then the 10 cm mark. Move the ball 3 cm every time. Keep the ball, timer and counting rule unchanged. Compare the times with the guesses. For the extension, keep 10 cm and move the ball only 1 cm, then predict and measure ten returns.
4. Stop if anything slips, touches a surface or starts circling. Check the knot, tape, board and clear space before repeating a run. If the motion fades before ten returns, leave the time blank. Do not push the ball to keep it moving.

[OpenStax, The Simple Pendulum](https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum) explains the restoring component of gravity and the dependence of the period on length. The offset is the same 3 cm for every length, so a child can set it by the width of the ball. Timing ten returns follows the Bates College pendulum experiment.[^5] This version substitutes soft clay and a taped pivot for laboratory equipment.

**Budget estimate.** Allow CZK 0–30 for the string, tape and clay used. Reuse a table, board, two books, ruler, scissors and felt-tip pen. Borrow a stopwatch or read elapsed seconds on an ordinary clock, allowing for coarser timing. No purchases or price survey recorded.

## 📐 Geometry

The [Blender model](scripts/pendulum_clock.py) uses [centimetres](dimensions.yaml). The 23 × 30 cm board is 1.6 cm thick. Two 10.5 × 18 × 2.5 cm books start 7 cm behind the front edge of the board. The string runs over the top lip under a strip of tape. The model reserves 3 cm of string for the knot and shows the 20 cm trial at rest.

`make model pendulum-clock` checked support contact, 5 cm overhang, tape placement, string reach, knot centring and clearance at rest and at both ends of each arc. The measured clearance is from the back of the clay to the vertical plane of the table edge.

| Pivot to centre (cm) | Horizontal offset each way (cm) | Table clearance (cm) |
| -------------------: | ------------------------------: | -------------------: |
|                   30 |                               3 |                 3.58 |
|                   20 |                               3 |                 3.58 |
|                   10 |                               3 |                 3.58 |

The static checks assume a fixed pivot and a centred knot. Tape grip, clay retention, friction at the edge, the hold of the weighted board, the child's reaction time, visibility of the last turn and timing accuracy need a family trial. No motion simulation, physical build or child trial is recorded.

## 🔬 Checked science

- The time of one swing of a simple pendulum depends on its length and on gravity, not on the mass.[^1] For a shorter string the time is shorter: with the standard formula and g = 9.81 m/s², ten swings take about 11.0 s at 30 cm, 9.0 s at 20 cm and 6.3 s at 10 cm. These numbers are our own arithmetic. A clay ball on a taped string is not an ideal point mass on a weightless string, so real times come out a little longer.
- For small starting angles the swing time hardly depends on how far the ball is pulled back.[^2] A 3 cm offset gives about 5.7° at 30 cm, 8.6° at 20 cm and 17.5° at 10 cm. The last is slightly above the roughly 15° the source names. By our own arithmetic it lengthens the 10 cm time by about 0.6 %, far less than the differences between the lengths.
- The same sideways shift tilts a shorter string more, and gravity pulls a more tilted pendulum back harder, so the ball returns sooner.[^3] The source gives the restoring force as −mg sin θ, about −(mg/L)s for a shift s. The playground swing is our own example of a pendulum with a longer or shorter length.
- Long strings and cords are a strangulation hazard for infants and very young children.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Coupled pendulums*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Timing a pendulum* and revise the trial instructions.
- **v1.1** — Cite the Bates College procedure for timing multiple swings.
- **v1.1** — Replace inaccessible sources for *Timing a pendulum* and update the supporting notes.
- **v1.1** — Add checked-science sources with computed swing times for each string length.
- **v1.0** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.0** — Introduce *Timing a pendulum* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Lab I - The Simple Pendulum, Bates College, Procedure. <https://abacus.bates.edu/~jsmedley/phys228/pendulum.htm>. "the time it takes for 10 complete cycles of the pendulum's motion at some fixed length." Fetched 2026-12-20.

[^1]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "The only things that affect the period of a simple pendulum are its length and the acceleration due to gravity." Fetched 2026-12-15.

[^2]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "for a pendulum is nearly independent of amplitude, especially if θ is less than about 15º". Fetched 2026-12-24.

[^3]: 16.4 The Simple Pendulum, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum>. "the net force on the bob is tangent to the arc and equals −mg sin θ". Fetched 2026-12-24.

[^4]: For Kids' Sake: Think Toy Safety, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf>. "Toys with long strings or cords are dangerous for infants and very young children." Fetched 2026-12-15.
