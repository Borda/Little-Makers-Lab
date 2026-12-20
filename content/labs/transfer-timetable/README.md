# 🚌 Can you make the connection?

Can a shorter route take longer because of a wait? Allow about 20 minutes for ages 7–12 with help reading or subtracting times. The other bus lab in the chapter explores the number of trips needed at different capacities. Here the number of seats never changes.

## 🧪 Family trial

On a clear indoor table, draw a map with stops A and C and a transfer at B. Copy the two routes and ride times from the card. Use a large clean lid or a square of folded paper as the passenger. If a small lid would be within reach of toddlers, put it away and use paper. [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

Start both routes at 9.00 from A. Slide the marker to C for the 20-minute direct bus. Use the same board and marker for the transfer route. Move to B and add the seven minutes on the first bus. Pause at B until the second bus leaves, then move to C and add eight minutes. Predict and repeat with the three alternate departure times. Only one of these departures is available in each trial. The wait and arrival pairs are 2 minutes and 9.17, 5 minutes and 9.20, then 9.24 after a 9-minute wait. The direct service arrives at 9.20 in each comparison.

The lines make a simplified map, with a visibly shorter route through B. The ride times are invented and fixed so children can isolate waiting. For the last challenge, reaching B at 9.10 would miss the 9.09 departure, while 9.12 is the earliest of the later alternatives. The exercise assumes an immediate change at B. Outside the model, walking between stops, accessibility and delays can change the connection. [PID Lítačka journey planning](https://pid.cz/informace-k-cestovani/mobilni-aplikace/)

Estimated extra cost is CZK 0 with scrap paper, a clean reused lid and borrowed pencils. No retail prices checked.

## 📐 Geometry

The [model](scripts/transfer_timetable.py) checks that the marker fits at all three stops on the [24 × 11 cm map](dimensions.yaml), that the drawn 18.60 cm route through B is shorter than the 21.37 cm direct line and that the alternate departures give earlier, equal and later arrivals. The marker keeps at least 1.00 cm of paper margin at all three stops. The opening render shows the clean marker at A. A child trial still needs to check whether the map and clock notation can be followed unaided.

## 🔬 Checked science

- Passenger travel time includes time aboard and time waiting for connections.[^2] The card adds the scheduled rides and the wait at one stop. A real trip can also include walking to and from stops.
- Small objects such as a lid are kept out of a baby's reach, so the card says to use folded paper when toddlers are near.[^1]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Can you make the connection?* and revise the trial instructions.
- Source ride and connection time.
- **v1.1** — Add a minute timeline to the map for tracking waits and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for flat disc construction.
- **v1.0** — Introduce *Can you make the connection?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Public Transit in America 2017, National Center for Transit Research, Figure 32 and discussion, PDF p. 42, archived by the U.S. Department of Transportation. <https://rosap.ntl.bts.gov/view/dot/55577/dot_55577_DS1.pdf#page=42>. "wait for the vehicle to arrive" Fetched 2026-12-16.

[^1]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep small objects, such as buttons, coins and small toy parts, out of your baby's reach." Fetched 2026-12-15.
