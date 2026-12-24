# 🌉 Lifting bridge

Ages 10–12 with an adult for the cutting, about 75 minutes (an estimate). How many paper clips on the pull string lift the same card bridge with no counterweight, with one plasticine ball on its tail and with two? The child builds a small bascule bridge that turns on a skewer, raises it until a boat with a tall mast can pass, and counts the clips needed for each counterweight. The [ruler seesaw](../ruler-seesaw/README.md) finds where one block balances two on a fixed beam. Here the counterweight belongs to a movable structure: it lets a small pull open a heavy deck, and the open deck has to clear the mast. The [sliding rack gate](../sliding-rack-gate/README.md) continues with an entrance that slides instead of turning.

The build has eleven stages with ten measurements, a knot at a set height and a string route to line up. That is why the range starts at 10. A younger child can be the bridge keeper with the red and green cards.

## 🧪 Family trial

Use a dry kitchen table indoors. Provide three matching toilet roll cores about 10 cm tall and 4.5 cm across, a 30 × 7 cm bridge and a 45 × 30 cm base cut from corrugated cardboard, one straw cut into three 7 cm pieces, a bamboo skewer at least 22 cm long, 70 cm of string, tape, plasticine, a tall cereal box about 30 cm high, 31 small paper clips (one becomes the hook), a pencil 15–19 cm long, a bottle cap, scissors, a ruler and coloured pencils.

01. An adult cuts two opposite V notches, 1 cm deep, into the top of two cores.
02. On the base, draw the notch line 18 cm from a shorter side, the middle line 15 cm from a longer side and the boat line 15 cm beyond the notch line. Colour a river around the boat line.
03. Tape the notched cores on the notch line with their centres 13 cm apart. Tape the third core on the middle line with its near edge 22 cm from the notch line.
04. Tape one straw piece across the underside of the bridge 6 cm from one end. The short end is the tail. Flip the bridge over its long edge.
05. Draw a cross on the tail, 2 cm from its edge. That is 4 cm from the skewer. Tape the string to the top of the long end, 5 mm from its edge.
06. An adult cuts the point off the skewer. Push the skewer through the straw, lay it in the notches and tape its ends to the cores. The long end rests on the third core.
07. Lift and lower the long end by hand and centre the bridge between the cores.
08. Tape a straw piece along both top edges of the cereal box. Tape the box upright with its front face 8 cm behind the notch line.
09. Run the string over both straws and down the back.
10. An adult bends a paper clip into a hook. Tie it on so its bottom hangs 20 cm above the base while the bridge is down.
11. Stand the pencil in plasticine in the bottle cap. Lift the bridge by hand and check that the boat passes. The boat then waits on its line beside the lowered bridge.

Hang clips straight on the hook one at a time until the bridge rises. Sail through and record the count without the hook. If 30 clips are not enough, write 30+, then check that the string and the skewer do not rub. Return the boat, hold the bridge, remove the clips and lower it. Repeat with one 2 cm plasticine ball pressed onto the cross, then with two side by side.

The optional [harbour cards](drawings/craft.svg) stay off the moving parts. Each of the three 105 × 67 mm boat cards has two windows to draw a crew and shows how many balls to use. The two signals use different shapes as well as colours. Each measures 54 × 67 mm. The exported sheet has a 50 × 50 mm calibration square.

The rising bridge stops when the clips touch the base. The deck then rests at about 57° and the boat can pass. Keep the card, string, hook height and ball size the same between rows. Repeat each row before comparing, because friction over the straws varies.

**Common first faults.** If the string slides off the straws it rubs on the box, so return it to their middle. If the clips reach the base while the bridge is still low, the hook hangs too low or the clips form a chain. Tie the hook at 20 cm and hang every clip on it.

**Why it works.** The deck's weight acts mostly in front of the skewer and turns the bridge down. A ball on the tail turns it the other way, so the clips only have to supply the difference. Once the deck starts to rise, the needed pull falls, so the bridge opens all the way to its stop. A friend sitting on the other side of a seesaw helps in the same way. At [Tower Bridge in London](https://www.towerbridge.org.uk/stories/what-type-of-bridge-is-tower-bridge), a counterweight on the short side of each pivot helps balance the longer span over the river.

**Safety.** An adult cuts the cardboard and the notches, cuts the point off the skewer before the child handles it and bends the hook. If the skewer slips out, stop and tape it again. Paper clips, bottle caps and plasticine are small parts; keep them away from children under three. The activity uses no water and no flame.

**Estimated budget.** Allow about CZK 20 for clips, plasticine, a skewer and tape. The cores, cardboard, straw, string, cereal box, pencil and cap are reused household items. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/lift_bridge.py) reads [centimetres](dimensions.yaml). Running `make model lift-bridge` measured:

| Check                                            | Result      |
| ------------------------------------------------ | ----------- |
| Skewer centre above the table (cm)               | 9.55        |
| Closed deck slope on the far roll (degrees)      | 1.69        |
| Side clearance between deck and each roll (cm)   | 0.75        |
| Skewer beyond each roll (cm)                     | 2.25        |
| Open stop after 17 cm of string travel (degrees) | 56.9        |
| Tip to tower straw at the stop (cm)              | 20.7        |
| Lowest tail or ball above the board (cm)         | 4.2         |
| Closest tail or ball to the tower (cm)           | 2.0         |
| Mast top / closed underside at the hull (cm)     | 20.1 / 10.1 |
| Open deck tip short of the hull (cm)             | 0.6         |

The notch depth of 1 cm holds the whole 0.3 cm skewer below the rim, and the 0.6 cm straw bore turns freely on it. The cores are 2.2 times as tall as they are wide and are taped to the base.

The model also prints estimated pulls from assumed densities (card 0.05 g/cm², plasticine 1.7 g/cm³, clip 0.45 g). These are not measurements and ignore friction over the straws:

| Balls on the tail (count) | Closing moment (g·cm) | Pull at rest (g) | Pull at the stop (g) | Clips before friction (count) |
| ------------------------- | --------------------- | ---------------- | -------------------- | ----------------------------- |
| 0                         | 94                    | 6.9              | 2.5                  | 15                            |
| 1                         | 66                    | 4.8              | 1.7                  | 11                            |
| 2                         | 38                    | 2.7              | 1.0                  | 6                             |

The estimated deck is 10.5 g, each 2 cm ball 7.1 g, and the string acts 13.7 cm from the skewer when the bridge is closed. The checks establish static fit and the expected order of the counts. Friction, the real card and clip masses, the counts reached and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- At Tower Bridge, each lifting span turns about a pivot shaft.[^1]
- A counterweight on the shorter side helps balance the span.[^2] The ball on the tail plays the same role in the model.
- Two children balance a seesaw when their turning effects cancel.[^5] In the model the ball and the clips together cancel the turning effect of the long part.
- The ball supplies part of the turning effect needed to lift the deck, so less force is needed at the same hook position.[^3] This prediction ignores friction.
- Small balls and small-part toys are kept away from children under 3.[^4]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Sliding rack gate*. Set the suggested age to 10–12 instead of 7–12. Set the time to 75 minutes instead of 45. Redraw the illustrations in the shared style. Rearrange the picture guide into 11 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Expand the bridge assembly and show how to check the string travel and reset.
- **v2.0** — Add ship and signal cards and clarify the pivot, hanging clips and reset between loads.
- **v1.1** — Specify the roll centres, far support edge, straw guides and reset between plasticine loads.
- **v1.0** — Use Tower Bridge and OpenStax to explain counterweights and torque.
- **v1.0** — Introduce *Lifting bridge* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What type of bridge is Tower Bridge?, Tower Bridge. <https://www.towerbridge.org.uk/stories/what-type-of-bridge-is-tower-bridge>. "These spans are balanced around a pivot shaft, built into the piers." Fetched 2026-12-15.

[^2]: What type of bridge is Tower Bridge?, Tower Bridge. <https://www.towerbridge.org.uk/stories/what-type-of-bridge-is-tower-bridge>. "a 422-ton counterweight" Fetched 2026-12-15.

[^5]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "When two children balance a seesaw as shown in Figure 9.8, they satisfy the two conditions for equilibrium." Fetched 2026-12-23.

[^3]: 9.2 The Second Condition for Equilibrium, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/9-2-the-second-condition-for-equilibrium>. "A smaller counterclockwise torque is produced by a smaller force" Fetched 2026-12-15.

[^4]: Toys, Safety Education Centers, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys>. "Keep small balls and toys with small parts away from children younger than age 3." Fetched 2026-12-15.
