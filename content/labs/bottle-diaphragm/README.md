# 🫁 Diaphragm in a bottle

Ages 7–12 with an adult, about 35 minutes. How wide does a small balloon inside a cut bottle get when the child pulls the rubber sheet at the bottom down by 2 cm and by 4 cm? The child pulls on the sheet only. Nothing blows into the straw, yet the balloon changes. The child sees that air goes in when the space inside the bottle grows. The earlier `paper-lungs` lab (paper lungs with bellows) pushed air into a bag from a squeezed bellows. That is the opposite direction of force to breathing in, and this lab replaces it. [Food pipe](../food-pipe/README.md) is the closest other lab in the chapter. It shows food pushed along by squeezing, not air moved by a growing space.

## 🧪 Family trial

Work at a kitchen table. Provide one empty 1.5 l PET bottle, one small balloon no longer than 10 cm uninflated (a water balloon or a small party balloon), one big round balloon that inflates to at least 30 cm, one straight 10 cm straw, a 2 cm ball of plasticine, tape, a 2 × 10 cm paper strip, sharp scissors for the adult, a clear 15 cm ruler and a pencil.

1. The child makes dots round the bottle 13 cm above its base. The adult cuts along them and tapes both cut edges. The kept top is the chest. The cut-off base is the stand between trials.
2. The adult stretches the small balloon by hand a few times. The child slides its neck 2 cm onto one end of the straw and wraps it with tape so no air can pass. The child pushes the free end of the straw out through the bottle neck from inside, so the balloon hangs inside the bottle. Plasticine plugs the neck round the straw, with 3 cm of straw left outside.
3. The adult ties a knot in the neck of the big balloon, cuts off its top third and throws the scrap away at once. The child stretches the rest over the cut edge with the knot outside and tapes it all round. This is the sheet, the model diaphragm. It should be flat and tight.
4. The child draws lines at 0, 2 and 4 cm on the paper strip and tapes it upright on the bottle, with the 0 line level with the knot. The clear ruler is taped level across the front of the bottle at the middle of the hanging balloon.
5. The adult holds the bottle above the table by its shoulders. The child reads the balloon width through the ruler, then pulls the knot down to the 2 cm line, holds it there and reads the width again. Letting go resets the model. Then the child pulls to the 4 cm line and reads the width.

Keep the same bottle, balloons, seal and ruler position for all three readings. Read with the eye level with the ruler. The ruler sits on the front of the bottle, so the reading is a little smaller than the true width. The error is the same each time, so the comparison stays fair. If the balloon does not go flat when the knot is released, air is leaking past the plasticine or the tape. Seal it and start again.

**Why it works.** Pulling the sheet down makes the space inside the bottle bigger. The same air spreads into more room, so it pushes on the walls more weakly than the air outside. The outside air pushes harder and flows in through the straw, which is the only open way in, and fills the balloon. When the sheet springs back, the space shrinks and the air leaves the same way. Blocking the straw with a finger leaves the balloon flat; a friend can block it while the child holds and pulls. The card names the outside air as the pusher.

**Where the model stops.** In the body the diaphragm is a dome-shaped muscle. It tightens and flattens downwards while other muscles lift the ribs, so the chest grows in two directions. Here a hand pulls a rubber sheet and the bottle wall stays rigid. The body has two lungs of spongy tissue full of tiny air sacs, joined to the windpipe by branching tubes. The model has one balloon on one straw. The [NHLBI page on how the lungs work](https://www.nhlbi.nih.gov/health/lungs) lists the diaphragm and the muscles of the chest wall as parts of the respiratory system. The pressure explanation follows standard physiology texts such as J. B. West, *Respiratory Physiology: The Essentials*. The bell-jar lung model is a common school demonstration, adapted here to a household bottle with a pull scale.

**Safety.** Only the adult cuts the bottle, and both cut edges are taped before the child handles them. Balloons and balloon scraps are a choking hazard for children under eight (US Consumer Product Safety Commission, balloon warning). The adult knots and cuts the big balloon and throws away the cut-off piece at once. Nobody puts the straw or a balloon in the mouth, and nobody blows into the straw. Use latex-free balloons if anyone has a latex allergy.

**Estimated budget.** Allow about CZK 30 for two balloons, a straw, plasticine and tape. The bottle and paper are reused. Borrow the scissors, ruler and pencil. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/bottle_diaphragm.py) reads [centimetres](dimensions.yaml) and uses the 1.5 l bottle profile of the [bottle jets](../bottle-jets/README.md) lab. Running `make model bottle-diaphragm` measured the following:

- The cut 13 cm above the base leaves an 18 cm top with 9 cm of straight wall and a 13 cm stand.
- The plasticine ring round the straw is 0.77 cm thick. The straw end sits 11 cm above the cut with 3 cm outside.
- The big balloon, 11 cm wide laid flat, stretches 1.30 times round the rim.
- The trapped air above the cut, up to the plasticine, is 842 cm³.
- The limp balloon hangs 3 cm to 11 cm above the cut, 3 cm clear of the sheet at rest. The ruler crosses it at 7 cm. The 0, 2 and 4 cm lines lie 2, 4 and 6 cm below the rim on a strip that ends 7 cm below it.

| Pull (cm) | Swept volume, cone to paraboloid (cm³) | Share of trapped air (%) |
| --------- | -------------------------------------- | ------------------------ |
| 2         | 42–63                                  | 5.0–7.5                  |
| 4         | 84–126                                 | 9.9–14.9                 |

The pulled sheet is bounded by a cone and a paraboloid of the same depth. If the whole 126 cm³ entered the balloon as a sphere, it would be 6.2 cm wide with its centre 7.9 cm above the cut, still 1.36 cm clear of the wall. The real balloon stays smaller because its rubber resists stretching. That is why the adult stretches it first.

The checks establish static fit only. The widths the balloon reaches, the stretch of the rubber, air leaks and completion by a child need a physical trial. The flat width of the big balloon and the uninflated length of the small one are assumptions. No family results are recorded.

## 🔬 Checked science

- When you breathe in, the diaphragm contracts and moves down, which makes the chest cavity larger.[^1] The rib muscles also lift the ribs.[^2] The model shows only the diaphragm and a rigid bottle wall.
- A larger space means lower pressure inside, so the higher outside pressure pushes air in.[^3][^4] Boyle's law says that when a gas has more volume, its pressure falls.[^5] In the model the trapped bottle air plays the part of the air around the lungs.
- Lungs are spongy organs.[^6] The model has one empty balloon on one straw.
- Balloon pieces are a choking hazard and children under eight need supervision with uninflated balloons.[^7][^8] The source is an older CPSC release.

## 📝 Changelog

- **v3.0** — Expand the illustrated bottle and membrane assembly to eight steps.
- **v2.0** — Add family play and discovery tasks to *Diaphragm in a bottle* and revise the trial instructions.
- **v1.1** — Lift the bottle off its stand and align the scale with the knot before measuring the balloon.
- **v1.0** — Introduce *Diaphragm in a bottle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "When the diaphragm contracts, it moves inferiorly toward the abdominal cavity, creating a larger thoracic cavity and more space for the lungs." Fetched 2026-12-15.

[^2]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "Contraction of the external intercostal muscles moves the ribs upward and outward, causing the rib cage to expand" Fetched 2026-12-15.

[^3]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "This increase in volume leads to a decrease in intra-alveolar pressure, creating a pressure lower than atmospheric pressure." Fetched 2026-12-15.

[^4]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "As a result, a pressure gradient is created that drives air into the lungs." Fetched 2026-12-15.

[^5]: 22.3 The Process of Breathing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/22-3-the-process-of-breathing>. "If volume increases, pressure decreases." Fetched 2026-12-15.

[^6]: How the Lungs Work, National Heart, Lung, and Blood Institute (NIH). <https://www.nhlbi.nih.gov/health/lungs>. "Your lungs are the pair of spongy, pinkish-gray organs in your chest." Fetched 2026-12-15.

[^7]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "These balloon pieces are easily sucked into the throat and lungs." Fetched 2026-12-15.

[^8]: CPSC Warns Consumers of Suffocation Danger Associated with Children's Balloons, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5087.pdf>. "the CPSC recommends that parents and guardians do not allow children under the age of eight to play with uninflated balloons without supervision." Fetched 2026-12-15.
