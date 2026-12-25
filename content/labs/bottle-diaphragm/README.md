# 🫁 Diaphragm in a bottle

Ages 7–12, about 25–50 minutes with an adult who cuts the bottle, the big balloon and a hole in the cap. How wide does a small balloon inside a cut bottle get when the child pulls the rubber sheet at the bottom down by 2 cm and by 4 cm? The child pulls on the sheet only. Nothing blows into the straw, yet the balloon changes. The child sees that air goes in when the space inside the bottle grows. [Food pipe](../food-pipe/README.md) is the closest other lab in the chapter. It shows food pushed along by squeezing, not air moved by a growing space.

## 🧪 Family trial

Work at a kitchen table. Provide one empty 1.5 l PET bottle with its cap, one small balloon no longer than 10 cm uninflated (a water balloon or a small party balloon), one big round balloon that inflates to at least 30 cm, one wide rubber band (1 cm wide and about 10 cm long laid flat, or two narrow ones), one straight straw, a 2 cm ball of plasticine, tape, paper for a 2 × 10 cm strip, scissors, a clear 15 cm ruler, a permanent marker, an awl and a wooden board.

1. **Adult, in advance.** Unscrew the cap, cut the bottle 13 cm above its base and tape both cut edges. The top part is the bottle in the instructions, the bottom part is the stand. Knot the big balloon, cut off its top third and throw the scrap away at once. The part with the knot is the sheet, the model diaphragm. Put the cap on the board, pierce its middle with the awl and widen the hole with the tip of the closed scissors until the straw fits tightly. A hole that pinches the straw shut stops the test, so look through the straw. Stay with the child during the whole activity.
2. The child cuts 10 cm of straw, marks it 2 cm from each end, holds the cap hollow side down and twists the straw up through the hole as far as the mark.
3. The child presses plasticine onto the top of the cap round the straw, stretches the small balloon five times by hand, slides it onto the lower end of the straw up to the mark and tapes the join.
4. The child stands the bottle neck up, lowers the balloon through the neck and screws the cap on tightly.
5. The child rests the bottle neck down in the stand, so both hands are free, stretches the sheet over the cut edge with the knot outside and tapes its edge all round, half on the sheet and half on the bottle. The rubber band goes over the tape where the sheet is underneath.
6. The child puts the bottle neck up on the stand and turns both until the limp balloon shows its narrowest side. The clear ruler goes across its middle, held by two 8 cm tapes near the sides of the bottle.
7. The child draws lines 0, 2 and 4 cm on the strip, with 0 in the middle, and tapes its top end above the rubber band with line 0 level with the hanging knot.
8. The child writes the width for 0 cm and a guess for 2 cm. One hand holds the bottle under its neck above the table, the other pulls the knot to the line. The child counts centimetres and millimetres between the edges of the balloon, lets go and writes. Letting go resets the model. The same follows for 4 cm.

Keep the same bottle, balloons, seal and ruler position for all three readings. The limp balloon is flat, and a flat balloon seen from its broad side can look narrower once it starts to fill. The narrow side avoids this. Read at eye level. The ruler sits on the front of the bottle, so the reading is a little smaller than the true width, in the same way each time. If the balloon does not go flat when the knot is released, air is leaking past the plasticine, the cap or the tape. If holding and reading together is too much for one child, a friend reads the ruler.

**Why it works.** Pulling the sheet down makes the space inside the bottle bigger. The same air spreads into more room, so it pushes on the walls more weakly than the air outside. The outside air flows in through the straw, which is the only open way in, and fills the balloon. When the sheet springs back, the space shrinks and the air leaves the same way. The older child tests this by asking a friend to block the straw.

**Sturdy enough to keep.** The straw used to stand in a lump of plasticine in the open neck. Now the cap holds it, and the plasticine on top only seals the gap, where the outside air presses it down. The rubber band clamps the tape and the sheet, so a pull does not peel the tape off. A tired balloon can be replaced by unscrewing the cap. The bottle stays bare, because a body round it would hide the balloon and the ruler.

**Where the model stops.** In the body the diaphragm is a muscle that contracts and moves down while other muscles lift the ribs, so the chest grows in more than one direction. Here a hand pulls a rubber sheet and the bottle wall stays rigid. Lungs are spongy organs, the model has one balloon on one straw. The bell-jar lung model is a common school demonstration, adapted here to a household bottle with a pull scale.

**Safety.** Only the adult cuts the bottle and the big balloon and pierces the cap on the board, and both cut edges are taped before the child handles them. Balloons and balloon scraps are a choking hazard.[^7][^8] The adult throws away the cut-off piece at once, stays with the child and keeps balloons away from younger brothers and sisters. Nobody puts the straw or a balloon in the mouth, and nobody blows into the straw. Use latex-free balloons if anyone has a latex allergy.

**Estimated budget.** Allow about CZK 30 for two balloons, a rubber band, a straw, plasticine and tape. The bottle, its cap and paper are reused. Borrow the scissors, ruler, marker, awl and board. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/bottle_diaphragm.py) reads [centimetres](dimensions.yaml) and uses the 1.5 l bottle profile of the [bottle jets](../bottle-jets/README.md) lab. Running `make model bottle-diaphragm` measured the following:

- The cut 13 cm above the base leaves an 18 cm top with 9 cm of straight wall and a 13 cm stand.
- The cap is 3 cm wide and 1.6 cm tall. The plasticine ring on it is at least 0.50 cm thick and needs 2.9 cm³, a 2 cm ball holds 4.2 cm³. The straw end sits 10.2 cm above the cut with 2 cm above the cap. The limp balloon, 3 cm wide, curls up inside the 2.14 cm neck.
- Resting neck down in the stand, the top sits on its shoulder 9.2 cm from the cut edge and the straw ends 2.0 cm above the bottom.
- The big balloon, 11 cm wide laid flat, stretches 1.30 times round the rim. The rubber band stretches 1.43 times and sits 2–3 cm from the cut edge, on the 2 cm wide tape that covers the edge of the sheet.
- The trapped air above the cut, up to the neck rim, is 855 cm³.
- The limp balloon hangs 2.2 cm to 10.2 cm above the cut, 2.2 cm clear of the sheet at rest. The ruler crosses it at 7 cm. The 0, 2 and 4 cm lines lie 2, 4 and 6 cm below the rim on a strip that ends 7 cm below it.

| Pull (cm) | Swept volume, cone to paraboloid (cm³) | Share of trapped air (%) |
| --------- | -------------------------------------- | ------------------------ |
| 2         | 42–63                                  | 4.9–7.3                  |
| 4         | 84–126                                 | 9.8–14.7                 |

The pulled sheet is bounded by a cone and a paraboloid of the same depth. If the whole 126 cm³ entered the balloon as a sphere, it would be 6.2 cm wide with its centre 7.1 cm above the cut, still 1.36 cm clear of the wall. The real balloon stays smaller because its rubber resists stretching. That is why the child stretches it first. With a 2 cm pull the change may be small.

The checks establish static fit only. The widths the balloon reaches, the stretch of the rubber, air leaks at the cap, whether the rubber band dents the cut edge and completion by a child need a physical trial. The flat width of the big balloon and the uninflated length and thickness of the small one are assumptions. No family results are recorded.

## 🔬 Checked science

- When you breathe in, the diaphragm contracts and moves down, which makes the chest cavity larger.[^1] The rib muscles also lift the ribs.[^2] The model shows only the diaphragm and a rigid bottle wall.
- A larger space means lower pressure inside, so the higher outside pressure pushes air in.[^3][^4] Boyle's law says that when a gas has more volume, its pressure falls.[^5] In the model the trapped bottle air plays the part of the air around the lungs.
- Lungs are spongy organs.[^6] The model has one empty balloon on one straw.
- Balloon pieces are a choking hazard and children under eight need supervision with uninflated balloons.[^7][^8] The source is an older CPSC release.

## 📝 Changelog

- **v4.1** — Hold the straw in the pierced bottle cap with a plasticine seal on top and clamp the rubber sheet with a wide rubber band over the tape. Add the cap, a rubber band, an awl and a board to the supplies. Set the time to 30–60 minutes and the picture guide to 8 steps.
- **v4.0** — Add a simpler start and a link to *Funnel stethoscope*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Expand the illustrated bottle and membrane assembly to eight steps.
- **v2.0** — Add family play and discovery tasks to *Diaphragm in a bottle* and revise the trial instructions.
- **v1.1** — Lift the bottle off its stand and align the scale with the knot before measuring the balloon.
- **v1.0** — Introduce *Diaphragm in a bottle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^7]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "These balloon pieces are easily sucked into the throat and lungs." Fetched 2026-12-15.

[^8]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "the CPSC recommends that parents and guardians do not allow children under the age of eight to play with uninflated balloons without supervision." Fetched 2026-12-15.

[^1]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "When the diaphragm contracts, it moves inferiorly toward the abdominal cavity, creating a larger thoracic cavity and more space for the lungs." Fetched 2026-12-15.

[^2]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "Contraction of the external intercostal muscles moves the ribs upward and outward, causing the rib cage to expand" Fetched 2026-12-15.

[^3]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "This increase in volume leads to a decrease in intra-alveolar pressure, creating a pressure lower than atmospheric pressure." Fetched 2026-12-15.

[^4]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "As a result, a pressure gradient is created that drives air into the lungs." Fetched 2026-12-15.

[^5]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "If volume increases, pressure decreases." Fetched 2026-12-15.

[^6]: How the Lungs Work, National Heart, Lung, and Blood Institute (NIH). <https://www.nhlbi.nih.gov/health/lungs>. "Your lungs are the pair of spongy, pinkish-gray organs in your chest." Fetched 2026-12-15.
