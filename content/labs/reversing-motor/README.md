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
- [California Department of Education](https://www.cde.ca.gov/ci/pl/electricalsafety.asp) covers dry workspaces, supervised use and equipment inspection.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Reversing a motor* with Czech and English instructions, printable illustrations and a 3D assembly model.
