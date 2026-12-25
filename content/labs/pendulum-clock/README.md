# 🕒 Timing a pendulum

Ages 7–12. The child builds, releases, counts and times alone. An adult only tests that the weighted rulers hold. Allow an estimated 15–45 minutes indoors. The [plumb line](../plumb-line/README.md) shows the vertical once the weight stops moving. Here the child uses a repeating motion to measure time. How long do ten full swings take when the string gets shorter?

## 🧪 Family trial

Use a sturdy table with clear space below the edge. Two flat rulers lie side by side under two heavy books and project 8 cm. Their zeros point outwards, so the child reads the overhang on the rulers. The rulers pinch the string between their edges. A clothes peg holds the free end on the right ruler, so the child changes the length by moving the peg. Keep the string away from necks and store the nut and string out of reach of babies and toddlers. See the [CPSC guidance on small parts and cords](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf#page=2).

1. Thread 50 cm of thin, light, non-stretch string through an M16 nut and tie it close above the nut with two knots. Lay the string along a ruler and mark 10, 20 and 30 cm from the middle of the nut with a felt-tip pen, because pencil hardly shows on string.
2. Lay both rulers over the table edge at their 8 cm marks and put the books across them. An adult tests that they hold. Lower the string into the gap 2 cm from the ends, push the rulers together and stick tape across both.
3. Look from the front and pull the string until the 30 cm mark is just under the rulers. Lay the free end over the right ruler and clip it to the outer edge. The length runs from the pinch at the lower edges of the rulers to the middle of the nut. Predict all three times in seconds.
4. Hold the string just above the nut. Move the nut its own width from rest and parallel to the table edge. Release without pushing and start the watch with the other hand. Count zero at release and one on the first return to the side of release. Stop on the tenth return, even if the arc has narrowed.
5. Record the time. Unclip the peg, pull the string up to the 20 cm and then the 10 cm mark and clip it again. Keep the nut, sideways shift, timer and counting rule unchanged. Compare the times with the guesses. For the extension, keep 10 cm and move the nut only half its width, then predict and measure ten returns.
6. Stop if anything slips, touches a surface or starts circling. Check the knots, tape, peg, books and clear space before repeating a run. If the motion fades before ten returns, leave the time blank. Do not push the nut to keep it moving.

The nut on its marked string is worth keeping. Wind the string round the nut, clip it with the peg and set the same three lengths again on any table edge. Without an M16 nut, any metal nut 2–3 cm wide works, because the shift is always one width of the nut in use.

[OpenStax, The Simple Pendulum](https://openstax.org/books/college-physics-2e/pages/16-4-the-simple-pendulum) explains the restoring component of gravity and the dependence of the period on length. The offset is one nut width for every length, so a child can set it without a ruler. Timing ten returns follows the Bates College pendulum experiment.[^5] This version substitutes a nut and two rulers for laboratory equipment.

**Budget estimate.** Allow CZK 0–40 for the nut, string and tape used. Reuse a table, two books, two rulers, a clothes peg, scissors and a felt-tip pen. Borrow a stopwatch or read elapsed seconds on an ordinary clock, allowing for coarser timing. No purchases or price survey recorded.

## 📐 Geometry

The [Blender model](scripts/pendulum_clock.py) uses [centimetres](dimensions.yaml). Two 30 × 3 × 0.3 cm rulers lie edge to edge with one string width between them. Two 15 × 20 × 2.4 cm books start 4 cm behind the table edge. The string hangs 2 cm from the free ends of the rulers. The nut is 2.4 cm across its flats. The model reserves 8 cm of string for the knots and shows the 20 cm trial at rest.

`make model pendulum-clock` checked the rulers on the table, the 8 cm overhang, the gap for the string, the jaws of the peg on the ruler and string, the tape between the peg and the table edge, the free end of the string and the clearance at rest and at both ends of each arc. The leaning string misses the lower jaw of the peg. The measured clearance is from the back of the nut to the vertical plane of the table edge.

| Pivot to centre (cm) | Horizontal offset each way (cm) | Table clearance (cm) |
| -------------------: | ------------------------------: | -------------------: |
|                   30 |                             2.4 |                 5.35 |
|                   20 |                             2.4 |                 5.35 |
|                   10 |                             2.4 |                 5.35 |

The static checks assume a fixed pivot at the lower edges of the rulers. The grip of the peg, the sliding of the string through the closed gap, the hold of the weighted rulers, the child's reaction time, visibility of the last turn and timing accuracy need a family trial. No motion simulation, physical build or child trial is recorded.

## 🔬 Checked science

- The time of one swing of a simple pendulum depends on its length and on gravity, not on the mass.[^1] For a shorter string the time is shorter: with the standard formula and g = 9.81 m/s², ten swings take about 11.0 s at 30 cm, 9.0 s at 20 cm and 6.3 s at 10 cm. These numbers are our own arithmetic. A nut on a pinched string is not an ideal point mass on a weightless string, so real times come out a little longer.
- For small starting angles the swing time hardly depends on how far the weight is pulled back.[^2] A 2.4 cm offset gives about 4.6° at 30 cm, 6.9° at 20 cm and 13.9° at 10 cm, all below the roughly 15° the source names. By our own arithmetic the last lengthens the 10 cm time by about 0.4 %, far less than the differences between the lengths.
- The same sideways shift tilts a shorter string more, and gravity pulls a more tilted pendulum back harder, so the nut returns sooner.[^3] The source gives the restoring force as −mg sin θ, about −(mg/L)s for a shift s. The playground swing is our own example of a pendulum with a longer or shorter length.
- Long strings and cords are a strangulation hazard for infants and very young children.[^4]

## 📝 Changelog

- **v4.0** — Rebuild *Timing a pendulum* with two weighted rulers that pinch the string, a nut in place of the clay ball and a clothes peg that sets the length. Move the nut its own width at each release. Replace one fault, redraw the pictures and print the time as 15–45 minutes.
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
