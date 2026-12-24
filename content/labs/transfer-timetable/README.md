# 🚌 Can you make the connection?

Which way reaches C sooner, the longer direct one or the shorter one with a change? Allow about 20 minutes for ages 7–12. The child counts squares instead of subtracting clock times, so an adult only checks where the first square after 9.00 lies. The other bus lab in the chapter explores the number of trips needed at different capacities. Here the number of seats never changes.

## 🧪 Family trial

Lay a sheet of A4 squared paper sideways on a clear indoor table. Copy the map with stops A and C and a transfer at B on the top half. Use a different colour for each ride. Under it trace a line 30 squares long and label every tenth square 9.00, 9.10, 9.20 and 9.30. One square stands for one minute. The model uses 5 mm squares. Any squared sheet with at least 30 squares across works.

Use a lid about 4 cm wide or a square of folded paper as the passenger. If a small lid would be within reach of toddlers, put it away and use paper. [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

Mark the way you expect to win with a star. Both ways start at 9.00 from A. Slide the marker to C and colour 20 squares for the direct bus. Return the marker to A and start a new row for the way through B. Colour the seven minutes on the first bus. Pause at B and leave the squares empty until the second bus leaves, then move to C and colour eight more. Repeat in a new row with the other departures. Only one of these departures is available in each trial. The wait and arrival pairs are 2 minutes and 9.17, 5 minutes and 9.20, then 9.24 after a 9-minute wait. The direct service arrives at 9.20 in each comparison, so the change wins once, ties once and loses once.

The construction page shows the map, the time line and the first empty squares at B. Troubleshooting covers a missing wait and a row that does not start at 9.00.

The lines make a simplified map, with a visibly shorter route through B. The ride times are invented and fixed so children can isolate waiting. In the challenge for ages 7–9 any departure from 9.07 on works. It beats the direct bus before 9.12. In the challenge for ages 10–12 the first bus reaches B at 9.10. That misses the 9.09 departure, and only a second bus at 9.10 or 9.11 still beats the direct one. The exercise assumes an immediate change at B. Outside the model, walking between stops, accessibility and delays can change the connection. [PID Lítačka journey planning](https://pid.cz/informace-k-cestovani/mobilni-aplikace/)

Estimated extra cost is CZK 0 with a sheet from an exercise book, a clean reused lid and borrowed pencils. No retail prices checked.

## 📐 Geometry

The [model](scripts/transfer_timetable.py) checks that the marker fits at all three stops on the [29.7 × 21 cm sheet](dimensions.yaml), that the drawn 20.54 cm route through B is shorter than the 23.04 cm direct line and that the alternate departures give earlier, equal and later arrivals. The marker keeps at least 2.85 cm of paper margin at all three stops. The 15.00 cm time line starts where two printed lines cross and covers 30 minutes. Seven rows for rides fit below it. The opening render shows the clean marker at A. A child trial still needs to check whether the map and clock notation can be followed unaided.

## 🔬 Checked science

- Passenger travel time includes time aboard and time waiting for connections.[^2] The card adds the scheduled rides and the wait at one stop. A real trip can also include walking to and from stops.
- Small objects such as a lid are kept out of a baby's reach, so the card says to use folded paper when toddlers are near.[^1]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Cable car*. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Can you make the connection?* and revise the trial instructions.
- Source ride and connection time.
- **v1.1** — Add a minute timeline to the map for tracking waits and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for flat disc construction.
- **v1.0** — Introduce *Can you make the connection?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Public Transit in America 2017, National Center for Transit Research, Figure 32 and discussion, PDF p. 42, archived by the U.S. Department of Transportation. <https://rosap.ntl.bts.gov/view/dot/55577/dot_55577_DS1.pdf#page=42>. "wait for the vehicle to arrive" Fetched 2026-12-16.

[^1]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep small objects, such as buttons, coins and small toy parts, out of your baby's reach." Fetched 2026-12-15.
