# 💨 Air spring in a syringe

Ages 5–12 with an adult, about 15 minutes. Block the tip of a needle-free syringe, push the plunger in and let go. How far does it spring back with air inside, and how far with water? The child feels the trapped air push back and sees the plunger jump out, then finds that water hardly gives at all. The [hydraulic hand](../hydraulic-hand/README.md) and the [hydraulic lift](../hydraulic-lift/README.md) also use syringes, but there water carries a push from one plunger to another through a tube. Here there is only one syringe with a blocked tip, and the question is whether what is inside can be squeezed and spring back.

## 🧪 Family trial

Work at a kitchen table on a folded towel, with a bowl of cold water. Provide one 20 ml needle-free syringe (a medicine or oral dosing syringe), one small rubber band of 3–4 cm across, one 8 cm strip of tape, a 30 cm ruler, a bowl and a towel.

1. Lay the syringe on the towel. Pull the plunger out until the front edge of the black seal is exactly on the 20 ml line.
2. Measure 2 cm from the seal towards the tip with the ruler and wrap the tape round the barrel there. This is the target.
3. Stretch the band over the thumb plate onto the plunger and slide it along until it touches the end of the barrel. The band is the marker: the barrel end pushes it along the plunger on the way in, and it rides back out with the plunger.
4. Over the bowl, block the tip gently with a fingertip. Predict, then push the plunger gently with the thumb until the seal reaches the tape or will not go further. Let go. Keep the finger on the tip.
5. Measure the gap between the band and the end of the barrel. That gap is the spring-back. Slide the band back to the barrel, lift the finger, pull the seal back to 20 and repeat with air.
6. The adult dips the tip into the bowl, draws water a little past the 20 line, turns the tip upwards, taps and pushes the bubble out until the seal is on 20. Repeat steps 4 and 5 with the same gentle push.
7. Reset: squirt the water back into the bowl over the towel and dry the syringe.

The kept conditions are the same syringe, the same start at 20 ml, the same tape target, the same gentle push and the same release. Only what is inside changes. The note "same plunger travel" cannot hold for water, because a blocked water-filled syringe will not let the seal reach the tape. The card therefore keeps the push the same and lets the travel be the result. Air is tested first while the syringe is dry. The repeat with air shows how much two runs of the same setting differ. The challenge with half water and half air changes one thing and invites a new guess.

**Why it springs back.** The plunger squeezes the trapped air into less space and the air pushes back harder. NASA's [Boyle's law page](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/boyles-law/) states that pressure times volume stays constant for an ideal gas at a fixed temperature, so a smaller volume means a higher pressure. Water is far stiffer. [Physics LibreTexts](<https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Book%3A_Classical_Mechanics_(Dourmashkin)/27%3A_Static_Fluids/27.5%3A_Compressibility_of_a_Fluid>) uses a bulk modulus of 2.2 GPa for water, so even a large pressure increase causes only a small change in volume. The card states the cause and leaves the distances for the child to measure. Rubber seal friction will hold the plunger short of the start, so the card never claims a full return.

**Safety.** Use only a needle-free syringe and never a syringe with a needle. Never point it at an eye, ear, mouth or another person. Block the tip with a fingertip gently, push gently and stop when it resists. A hard push on water can squirt past the finger, so keep the tip over the bowl. Water strongly warrants adult help, and the adult draws the water up. Wipe up spills at once so nobody slips. Keep the rubber band and any syringe cap away from children under three, as they are small parts. Use a fresh syringe that has never held medicine, or one washed out and kept only for play.

**Estimated budget.** Allow about CZK 20–40 for a 20 ml needle-free syringe from a pharmacy. The rubber band, tape, ruler, bowl and towel come from the household. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/syringe_spring.py) reads [centimetres](dimensions.yaml). The syringe sizes are design assumptions for a common 20 ml syringe, not measurements of a particular product: a 1.91 cm bore, a 9 cm barrel, a 0.9 cm seal and a 10 cm rod of two crossed 1.6 cm fins. The 20 ml line follows from the bore, not from a printed scale. Measure the real syringe before relying on the numbers.

Running `make model syringe-spring` gave these values:

| Check                                           | Value |
| ----------------------------------------------- | ----- |
| Bore area (cm²)                                 | 2.865 |
| Length of 1 ml on the barrel (mm)               | 3.49  |
| 20 ml line from the inner front (cm)            | 6.98  |
| Rod past the barrel end at the start (cm)       | 8.88  |
| Seal front after a 2 cm push (ml)               | 14.27 |
| Rod left between band and plate after push (cm) | 6.58  |

The model also checks that the seal stays inside the barrel at the start, that the tape target lies on the scale, that the fingertip covers the 0.42 cm tip, that the whole syringe fits along the 30 cm ruler and that the flange clears the towel so the syringe lies on its barrel and thumb plate.

Ideal estimates printed by the model, not measurements: squeezing 20 ml of air to 14.27 ml raises it 40.7 kPa above room pressure. That needs about 11.7 N on the plunger, under the 20 N design limit for a child's thumb, and presses on the fingertip with about 0.13 N. The same force on water would move the plunger about 0.001 mm.

The checks establish static fit and the ideal pressures. Seal friction, leaks past the finger or the seal, the grip and slide of the band on the rod, trapped bubbles, real thumb strength, the spring-back distances and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- Pushing the plunger squeezes the trapped air into a smaller space and raises its pressure, so the air pushes back.[^1][^2] Boyle's law is exact only for an ideal gas at a fixed temperature, so the card gives no numbers; a quick push warms the air a little and the seal can leak.
- Water hardly squeezes: one extra atmosphere of pressure shrinks it by about 46 parts per million, so a blocked syringe full of water gives almost no spring-back.[^3][^4]
- A bouncing ball springs back for the same reason: it squashes, the air inside is compressed, and the extra pressure pushes the ball away from the ground.[^5] The source is about a basketball and says some energy also goes into bending the rubber, so a ball's skin matters too and the card's comparison is a simple picture.

## 📝 Changelog

- **v1.1** — Show three turns of the elastic band in the walkthrough and construction detail.
- **v1.0** — Cite Physics LibreTexts for the bulk modulus of water.
- **v1.0** — Introduce *Air spring in a syringe* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Boyle's Law, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/boyles-law/>. "Boyle observed that the product of the pressure and volume are observed to be nearly constant." Fetched 2026-12-15.

[^2]: Boyle's Law, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/boyles-law/>. "The product of pressure and volume is exactly a constant for an ideal gas" Fetched 2026-12-15.

[^3]: Compressibility of Liquids, HyperPhysics, Georgia State University. <https://hyperphysics.gsu.edu/hbase/tables/compress.html>. "For each atmosphere increase in pressure, the volume of water would decrease 46.4 parts per million." Fetched 2026-12-15.

[^4]: 27.5: Compressibility of a Fluid, Physics LibreTexts. <https://phys.libretexts.org/Bookshelves/Classical_Mechanics/Book%3A_Classical_Mechanics_(Dourmashkin)/27%3A_Static_Fluids/27.5%3A_Compressibility_of_a_Fluid>. "If the bulk modulus of a material is very large, a large pressure change will result in only a small volume change." Fetched 2026-12-15.

[^5]: Why do Basketballs Bounce?, Physics Van, University of Illinois. <https://van.physics.illinois.edu/ask/listing/103>. "The ball compresses a little as it squashes, and the energy it picked up as it fell mostly goes into compressing the air inside." Fetched 2026-12-15.
