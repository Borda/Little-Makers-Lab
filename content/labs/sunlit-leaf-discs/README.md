# 🍃 Leaf discs in the light

Ages 9–12 with an adult, about 60 minutes of which most is waiting. How many of 10 spinach discs float up in 45 minutes under a lamp, and how many in a covered glass? The child sees the same discs sink after a vacuum pull and then rise only where the light reaches them, and reads the count at 15, 30 and 45 minutes. The closest lab is [cabbage veins](../cabbage-veins/README.md), where a leaf draws water up. Here the water is not the question: the leaf makes a gas, and the gas lifts the disc. The single changed condition is light.

## 🧪 Family trial

Use a kitchen table in a dim room, away from a window and a radiator. Provide 2 fresh dark spinach leaves, 300 ml of water, ⅛ teaspoon of baking soda, 1 drop of washing-up liquid, a 20 ml syringe without a needle, a straw, a saucer, a pencil, 2 matching glasses, a cool LED desk lamp, a cardboard box that stands over a glass and a clock.

1. Lay a leaf face up on the saucer and press the straw straight down between the veins. Push each disc out with the pencil and cut 20.
2. An adult stirs the baking soda and the drop of washing-up liquid into the water. Take the plunger out of the syringe, drop in the 20 discs, put the plunger back, dip the tip in the solution and draw in 10 ml.
3. Hold the syringe with the tip up and push out the air until a drop shows. Seal the tip with a finger, pull the plunger back to the 20 ml mark and hold 10 seconds. Let go and repeat until the discs sink.
4. Take out the plunger and pour the discs with the solution into two glasses, 10 each. Top both up to 100 ml. The adult sets the lamp 15 cm above the water of glass A and covers glass B with the box.
5. Predict, then count at 15, 30 and 45 minutes how many discs in each glass are off the bottom. Lift the box off B only for the count. To repeat, use new discs, because discs that have floated hold gas.

Both glasses hold the same leaf, number of discs, solution and room. Only the light differs. Keep the cable and hands dry. If no disc floats by 45 minutes, record that, check that the lamp is a bright LED and that the discs all sank at the start. Do not move the lamp during one trial.

**Why the discs rise.** Light drives photosynthesis in the leaf. The disc takes up carbon dioxide from the dissolved baking soda and gives out oxygen, which collects in the air spaces of the leaf and lifts the disc. Vacuum pulls the air out of those spaces and fills them with solution, so the discs start on the bottom. Without light no oxygen forms, so the disc stays down. The method is the leaf disc floating assay of Steucek and Hill, "Photosynthesis I. An assay utilizing leaf disks", *The American Biology Teacher* 47 (1985). A teacher protocol that matches this card (spinach, a straw punch, a syringe of at least 5 ml, a 10 second vacuum repeated three times and a lamp 15 cm away) is on the [Carolina Biological Supply knowledge page](https://knowledge.carolina.com/discipline/earth-environmental/photosynthesis-and-floating-leaf-disks/), fetched and read for this lab. It uses 1 g of baking soda per gallon and 12 discs, so the card's ⅛ teaspoon in 300 ml (about 0.2 per cent), 10 discs per glass and a covered glass as the control are adapted values. Several school protocols use a similar ⅛ teaspoon in 300 ml. The card gives no expected count.

**Safety.** The syringe has no needle and an adult supervises its use. An adult places the mains lamp, keeps the cable and hands dry and keeps the lamp away from the water: use a cool LED bulb that does not heat the glass. Water on a table warrants adult help. Neither the soda solution nor the spinach is food for this activity. Small discs and the syringe stay away from children under three. Pour the solution down the sink and wash the hands afterwards. These points come from the design and general household practice. No safety source was fetched for them.

**Estimated budget.** Allow about CZK 60 for spinach, baking soda, a needle-free syringe and a straw. Borrow the glasses, lamp, box, clock and saucer. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/sunlit_leaf_discs.py) reads [centimetres](dimensions.yaml). Running `make model sunlit-leaf-discs` measured the layout below.

| Check          | Measured                                                                                                 |
| -------------- | -------------------------------------------------------------------------------------------------------- |
| Glasses        | 2 matching glasses of 337 ml, each with 100 ml of solution 2.60 cm deep                                  |
| Discs          | 10 per glass lying on the floor, all within 1.77 cm of the centre, none touching                         |
| Lamp over A    | Head 15.00 cm above the water and 8.8 cm above the rim, wider than the glass                             |
| Box over B     | 11.1 cm wide, 1.50 cm clear at the sides and 1.5 cm above the 9 cm glass                                 |
| Leaf and straw | 8 by 5 cm leaf gives 20 punch positions clear of the midrib. The 0.56 cm straw bore holds a 0.55 cm disc |
| Syringe        | 7.05 cm barrel for 20 ml. With 10 ml loaded and 20 discs, 9.8 ml of draw remains for the vacuum          |

The discs are modelled 0.55 cm across and 0.05 cm thick, which is thicker than a real leaf disc. The disc size, the solution depth, the lamp distance and the soda dose are design values in `dimensions.yaml`, not measurements.

The checks establish static fit. How long the discs take to rise under a household LED lamp, whether all discs sink after three pulls, the count in the covered glass, the effect of room temperature and how a child pulls the plunger need a physical trial. No family results are recorded.

## 🔬 Checked science

- In the light, oxygen from photosynthesis collects in the leaf’s air spaces and helps the disc float.[^1]
- In the dark, photosynthesis stops supplying oxygen. A disc that starts on the bottom is therefore expected to stay there.[^2] The reference also suggests moving floating discs into darkness to see if they sink.
- The vacuum step pulls air out of the leaf and fills it with solution, so the discs start on the bottom.[^3]
- Water plants make bubbles too: simplified.[^4] The source mentions oxygen bubbles from an elodea stem but does not call it a pond plant, and calls bubble counting on it unreliable as a measurement.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Leaf discs in the light* and revise the trial instructions.
- **v1.0** — Replace inaccessible sources for *Leaf discs in the light* and update the supporting notes.
- **v1.0** — Introduce *Leaf discs in the light* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Purification v. Population: Green v. Gray, floating leaf disk assay, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2000/6/00.06.04/4>. "the oxygen produced will form gas bubbles and the leaf would re-float." Fetched 2026-12-15.

[^2]: Photosynthesis in Leaf Disks, p. 1, University of Colorado Boulder. <https://www.colorado.edu/bsi/sites/default/files/attached-files/photoinleafdiskslesson.pdf>. "in the dark to determine if the disks will sink after photosynthesis ceases." Fetched 2026-12-15.

[^3]: Purification v. Population: Green v. Gray, floating leaf disk assay, Yale-New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/2000/6/00.06.04/4>. "infiltration solution enters this space when the vacuum is released" Fetched 2026-12-15.

[^4]: Science at Home: Photosynthesis, Molecular and Cellular Biology, University of Arizona. <https://mcb.arizona.edu/outreach/resources/science-at-home/photosynthesis>. "counting oxygen bubbles generated by an elodea stem" Fetched 2026-12-15.
