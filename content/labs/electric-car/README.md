# 🚗 Electric car

Time three trips of the same low-voltage motor car on the same level metre course. Mark two lines with low-tack tape, 1 m apart using the same tape reference at both ends. Use the nose of the car at both crossings. Keep the floor, car, starting position and timing roles fixed. The adult switches on and releases the car at the start without a push. The child times from release to the nose crossing the finish. Repeated hand timings include reaction-time variation.

## 🧪 Family trial

On a dry indoor floor, choose a straight run away from stairs, traffic and furniture. Clear extra space beyond the finish so the adult can switch off and collect the car safely. Use an intact borrowed classroom car with a prewired low-voltage battery supply rated up to 3 V and cover closed. Keep hands away from turning wheels and leave the circuit intact. Keep the car away from mains and stop if it veers, stalls, heats or shows damage. Use the sample if no suitable car is available.

The sample shows six invented stopwatch readings for three trips. Subtract the starting reading from the finishing reading to obtain 4 s, 3 s and 5 s. These are sample times, with no live run measured. A metre divided by each time in seconds gives the corresponding average speed in m/s. Tape from home costs an estimated CZK 5–15. Borrow the car, tape measure and stopwatch. No purchases recorded.

## 📐 Geometry

The [model](scripts/electric_car.py) checks that the nose crosses the start and finish 100.00 cm apart, each of the four wheels contacts the floor, and each tyre clears the chassis by 0.60 cm. The [dimensions](dimensions.yaml) describe the representative closed model. The same geometry applies to all repeats. Motor performance, physical runs, child use and print trials remain pending.

## 📚 Sources

- [OpenStax Physics, Speed and Velocity](https://openstax.org/books/physics/pages/2-2-speed-and-velocity) defines average speed as distance divided by elapsed time.
- [JICA primary science lesson on measuring motion](https://www.jica.go.jp/Resource/project/png/004/materials/ku57pq00003t6ut6-att/g4_science_text_04.pdf#page=6) uses a toy car and stopwatch to measure distance and time. The card fixes distance and measures elapsed time from the same reference on the car.

## 🔬 Checked science

- A weaker battery has a lower output voltage.[^1][^2]
- A brushed DC motor’s steady speed without a load is approximately proportional to its supply voltage. This suggests that a lower voltage can slow the same car.[^3] The card describes the change in terms of current. The motor’s current also depends on its load.
- Average speed is distance divided by time, so over the same 1 m a longer time means a lower average speed.[^4]
- Safety limits (a kit up to 3 V, a dry floor, no mains, stop for heat or damage) are design choices of this card, not science claims; the earlier safety page could not be opened (see report), so no source is cited for them.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Electric car* and revise the trial instructions.
- **v2.0** — Add weaker-battery runs with a new prediction and a battery comparison in the Improve section.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Electric car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: College Physics, 21.2 Electromotive Force: Terminal Voltage (OpenStax), LibreTexts Physics. <https://phys.libretexts.org/Bookshelves/College_Physics/College_Physics_1e_(OpenStax)/21%3A_Circuits_Bioelectricity_and_DC_Instruments/21.02%3A_Electromotive_Force_-_Terminal_Voltage>. "Their gradual dimming implies that battery output voltage decreases as the battery is depleted." Fetched 2026-12-15.

[^2]: Battery With Internal Resistance, HyperPhysics, Georgia State University. <https://hyperphysics.gsu.edu/hbase/electric/dcex6.html>. "it has built up enough internal resistance that it can no longer supply a useful amount of power to an external load." Fetched 2026-12-15.

[^3]: DC motors: speed and direction control, Physical Computing Makerspace, University of Massachusetts Amherst, “Speed, torque and back-EMF”. <https://make.cs.umass.edu/uc/dc-motors.html>. "the speed is approximately proportional to the voltage." Fetched 2026-12-20.

[^4]: Physics, 2.2 Speed and Velocity, OpenStax. <https://openstax.org/books/physics/pages/2-2-speed-and-velocity>. "Average speed, vavg, is the distance traveled divided by the time during which the motion occurs." Fetched 2026-12-15.
