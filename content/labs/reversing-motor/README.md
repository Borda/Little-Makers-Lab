# 🔄 Reversing a motor

What happens to rotation when the two leads of a brushed DC motor swap places? [One-way light](../one-way-lights/README.md) compares whether a diode conducts. This activity compares rotation with the same motor and viewing side.

## 🧪 Family trial

On a dry indoor table, copy the motor and the battery symbol. Cut two 4 × 4 cm cards. Draw a pair of straight leads on A and a crossed pair on B, with the same four ends in both drawings. Keep the two lines separate where they cross. Place A, B and then A again in the opening, always with the same edge facing the motor. Take the first arrow as a reference. Predict the second and third arrows, then trace from + to see which motor terminal the positive lead reaches. Compare with the arrows in the printed drawings and record a rotation arrow for each pose. The starting arrow is an illustrative example. A real motor’s first direction depends on its arrangement and the side you watch.

An adult can verify the prediction with a borrowed prewired classroom demonstrator on an enclosed AA supply. Use a two-lead brushed DC motor with a guarded direction indicator and a built-in reversing control. Leave the guard in place and use the kit as its maker directs. Keep fingers and hair clear. Switch off and wait for it to stop fully before changing direction. Work on a dry table away from outlets. Stop on damage, warming or a jam. Keep the motor, supply, viewing side and load the same. Record the observed arrows separately. The estimated 20 minutes includes making both cards. Reused paper and household tools can bring costs to CZK 0.

## 📐 Model

The [Blender assembly](scripts/reversing_motor.py) uses the [dimensions in centimetres](dimensions.yaml). The 4 × 4 cm cards seat on the same paper circuit and align at all four path ends. The model measured 2.40 cm between the contacts and confirmed that the positive lead meets the left, right and left motor-side port in A, B and C respectively. Electrical operation, rotation speed, print use and family trials remain pending.

## 📚 Sources

- [SparkFun’s brushed-motor guide](https://learn.sparkfun.com/tutorials/motors-and-selecting-the-right-one/dc-brush-motors---the-classic) explains why reversing polarity at the contacts reverses a brushed DC motor.
- [Pololu’s motor controller documentation](https://www.pololu.com/docs/0J44/4.1) describes the additional current drawn by an abrupt reversal. The classroom demonstration waits for the motor to stop before reversing.

## 🔬 Checked science

- Switching the positive and negative connections of a permanent-magnet DC motor reverses the direction it turns.[^1][^2]
- Which way the motor turns depends on how the power supply is connected to its brushes, which is why the swapped leads on card B give the opposite arrow.[^1]
- A motor should slow down before its direction is reversed, which is why the adult waits for it to stop between changes.[^3] The source stops a laboratory motor before reversing it. Waiting for a full stop on the battery kit is the card’s precaution.
- The example on the card that a battery car reverses this way: unable to verify (no allowed source found); it is kept and listed for the family.
- Safety limits (a guarded kit, a dry table, no outlets, stop for heat, damage or a jam) are design choices of this card, not science claims; the earlier safety page could not be opened (see report), so no source is cited for them.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Reversing a motor* and revise the trial instructions.
- **v1.1** — Add checked-science sources on reversing motors and a direction indicator to the kit.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Reversing a motor* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 68.50 Permanent magnet DC motor, Lecture Demonstrations, Department of Physics, University of California Santa Barbara. <https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/68.50.html>. "you can reverse the direction of the motor by switching the positive and negative power supply connections." Fetched 2026-12-15.

[^2]: Current direction and the light emitting diode (LED), Department of Physics and Astronomy, University of Kentucky. <https://www.pa.uky.edu/sciworks/em/preview/volt3.htm>. "when you reverse the current, it turns the other way" Fetched 2026-12-15.

[^3]: Characterization of Mechanical and Electromechanical Properties of Single Tape High Temperature Superconductors for Applications in High Field Fusion Magnets, Mario Delgado, Tufts University, text following Fig. 3.7. <https://dl.tufts.edu/downloads/7w62fn64n?filename=hq37w1679.pdf#page=33>. "At this point, the motor is stopped, and then reversed at the same rate as the loading." Fetched 2026-12-20.
