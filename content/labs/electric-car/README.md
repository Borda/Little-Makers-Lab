# 🚗 Electric car

A child aged 7–12 times three runs of one battery toy car over the same 1 m course: two with fresh batteries and one with weaker ones. The child tapes the course, switches the car on, times it and catches it. An adult checks the car and puts in the batteries.

## 🧪 Family trial

Tape two lines on a dry, level floor away from stairs, traffic and furniture. Measure 1 m between the edges the car crosses first and leave another metre clear past the finish. The nose of the car marks both crossings.

**Rolling start.** The car sets off 30 cm before the first tape. The hand that flips the switch has time to reach the stopwatch. If a child needs longer, all three runs start 60 cm before it. Both crossings are timed in the same way. Nobody pushes the car.

**Batteries.** Use a ready-made car rated up to 3 V, with the wires left alone and no mains power. An adult swaps all the cells together and never mixes fresh and weaker ones. Take the weaker set, of the same type, from a toy that has already slowed down. Without a weaker set, keep the runs with fresh batteries and repeat later when the car slows. Stop if the car veers, stalls, heats up or shows damage. Lift it from above, away from the wheels.

**Reading the result.** Hand timing in whole seconds can differ by about a second between equal runs, which is why the first two runs are alike. If a run takes less than 6 seconds, move the finish 1 m at a time until it takes longer and time all the runs again, so the difference has room to show. Use a hallway or a slower car when the room is too short. The last challenge doubles or halves the track, whichever fits. Allow about 20 minutes. Tape costs an estimated CZK 5–15 and a fresh set of batteries about CZK 40. Borrow the car, tape measure and stopwatch. No purchases recorded.

## 📐 Geometry

The [model](scripts/electric_car.py) checks that the nose meets the near edges of the two tapes 100.00 cm apart, each of the four wheels touches the floor and each tyre clears the chassis by 0.60 cm. The [dimensions](dimensions.yaml) describe a representative closed car. The 30 cm rolling start is a setting for the text and drawings and is not modelled. The vector opening is projected with the camera of the rendered one. Motor performance, physical runs, child use and print trials remain pending.

## 🔬 Checked science

- A weaker battery has a lower output voltage, and car lights left on grow dim as the battery runs down.[^1][^2]
- A brushed DC motor’s steady speed without a load is approximately proportional to its supply voltage, so a lower voltage can slow the same car.[^3] Simplified: the card calls the lower voltage a weaker push on the current. A driving car carries a load, so its speed need not fall in exact proportion.
- Average speed is distance divided by time, so over the same 1 m a longer time means a lower average speed.[^4]
- The limits (a car up to 3 V, a dry floor, no mains, stop for heat or damage) and the reaction-time estimate are design choices of this card. No source is cited for them.

## 📝 Changelog

- **v4.2** — Bring the build closer in the opening picture.
- **v4.1** — Clarify the challenges, the troubleshooting and building step 6. Correct the English wording of steps 2 and 4.
- **v4.0** — Add a simpler start and a link to *Crawler tractor*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Electric car* and revise the trial instructions.
- **v2.0** — Add weaker-battery runs with a new prediction and a battery comparison in the Improve section.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Electric car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: College Physics 2e, 21.2 Electromotive Force: Terminal Voltage, OpenStax. <https://openstax.org/books/college-physics-2e/pages/21-2-electromotive-force-terminal-voltage>. "Their gradual dimming implies that battery output voltage decreases as the battery is depleted." Fetched 2026-12-24.

[^2]: Battery With Internal Resistance, HyperPhysics, Georgia State University. <https://hyperphysics.gsu.edu/hbase/electric/dcex6.html>. "it has built up enough internal resistance that it can no longer supply a useful amount of power to an external load." Fetched 2026-12-15.

[^3]: DC motors: speed and direction control, Physical Computing Makerspace, University of Massachusetts Amherst, “Speed, torque and back-EMF”. <https://make.cs.umass.edu/uc/dc-motors.html>. "the speed is approximately proportional to the voltage." Fetched 2026-12-20.

[^4]: Physics, 2.2 Speed and Velocity, OpenStax. <https://openstax.org/books/physics/pages/2-2-speed-and-velocity>. "Average speed, vavg, is the distance traveled divided by the time during which the motion occurs." Fetched 2026-12-15.
