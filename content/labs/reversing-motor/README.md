# 🔄 Reversing a motor

What happens to rotation when the two leads of a brushed DC motor swap places? [One-way light](../one-way-lights/README.md) compares whether a diode conducts. This activity compares rotation with the same motor and viewing side.

## 🧪 Family trial

On a dry indoor table, cut a quarter of an A4 sheet and two 4 × 4 cm cards of yellow paper. Mark the top and bottom edges of each card 1 cm from both corners. Draw a pair of straight leads on A and a crossed pair on B. The lead that starts at the bottom left is red. Break the other lead where the two cross. Lay A on the white paper, draw around it and continue its four lines to a motor above and a battery below, with + on the left.

Card A sets the reference. Trace from + to the motor and read the direction from the key: a current that enters on the left turns the motor one way, on the right the other way. Predict B and the return to A before tracing them. The key shows a rule and leaves the path on each card to the child. It is a chosen example. A real motor’s first direction depends on its build and the side you watch, so only the change of direction carries over to the kit.

An adult can verify the prediction with a borrowed prewired classroom demonstrator on an enclosed AA supply. Use a two-lead brushed DC motor with a guarded direction indicator and a built-in reversing control. Leave the guard in place and use the kit as its maker directs. Keep fingers and hair clear. Switch off and wait for it to stop fully before changing direction. Work on a dry table away from outlets. Stop on damage, warming or a jam. Keep the motor, supply, viewing side and load the same. The estimated 20 minutes includes making both cards. Reused paper and household tools can bring costs to CZK 0.

## 📐 Model

The [Blender assembly](scripts/reversing_motor.py) uses the [dimensions in centimetres](dimensions.yaml). The 4 × 4 cm cards seat on the same paper circuit and align at all four path ends. The model measured 2.00 cm between the contacts and confirmed that the positive lead meets the left, right and left motor-side port with cards A, B and A again. Electrical operation, rotation speed, print use and family trials remain pending.

## 🔬 Checked science

- Switching the positive and negative connections of a permanent-magnet DC motor reverses the direction it turns, so the swapped leads on card B give the opposite arrow.[^1][^2][^4]
- Current in the coil lets the magnets turn it, and the direction of the force follows the direction of the current.[^5][^6]
- A motor vehicle can go backwards when its motor is driven the other way.[^7] The source describes a small student car.
- Waiting for a full stop before reversing, the guarded kit, the dry table, no outlets and stopping for heat, damage or a jam are design choices of this card, not science claims. A manufacturer notes the extra load of an abrupt reversal.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Electric car*. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Reversing a motor* and revise the trial instructions.
- **v1.1** — Add checked-science sources on reversing motors and a direction indicator to the kit.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Reversing a motor* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 68.50 Permanent magnet DC motor, Lecture Demonstrations, Department of Physics, University of California Santa Barbara. <https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/68.50.html>. "you can reverse the direction of the motor by switching the positive and negative power supply connections." Fetched 2026-12-15.

[^2]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "when you reverse the current, it turns the other way" Fetched 2026-12-15.

[^4]: DC Motors: The Basics, ITP Physical Computing, New York University. <https://itp.nyu.edu/physcomp/lessons/dc-motors-the-basics/>. "By switching the polarity of the terminals, you reverse the direction of the motor." Fetched 2026-12-24.

[^5]: College Physics 2e, §22.8 Torque on a Current Loop: Motors and Meters, OpenStax. <https://openstax.org/books/college-physics-2e/pages/22-8-torque-on-a-current-loop-motors-and-meters>. "When current is passed through the loops, the magnetic field exerts torque on the loops, which rotates a shaft." Fetched 2026-12-24.

[^6]: College Physics 2e, §22.7 Magnetic Force on a Current-Carrying Conductor, OpenStax. <https://openstax.org/books/college-physics-2e/pages/22-7-magnetic-force-on-a-current-carrying-conductor>. "The direction of this force is given by RHR-1, with the thumb in the direction of the current" Fetched 2026-12-24.

[^7]: Using an H-Bridge, ECE 110, University of Illinois. <https://courses.grainger.illinois.edu/ece110/sp2022/content/labs/Experiments/IC_Hbridge_SP22.pdf>. "the H-bridge will provide the ability to go backwards while also retaining speed control of the motors" Fetched 2026-12-24.

[^3]: Pololu motor controller guide, §4.1, a craft source. <https://www.pololu.com/docs/0J44/4.1>. "it draws nearly twice the stall current if abruptly switched from full speed in one direction to full speed in the other direction" Fetched 2026-12-24.
