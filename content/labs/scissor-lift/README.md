# ✂️ Cardboard scissor lift

Slide one pair of feet towards the other and compare how much the deck rises for two equal moves. Two green and two orange strips form a double X between two equal folded panels, the base and the deck. Five wooden skewers in straw sleeves join them, and balls of clay stop the skewers. The [hydraulic lift](../hydraulic-lift/) transfers motion with water. The [crank and piston](../piston-crank/) moves a slider by turning a crank. The [swing-out shelf](../sliding-shelf/) follows, where equal strips keep a shelf level.

## 🧪 Family trial

1. Glue the four strips of the sheet to cardboard 2–3 mm thick, then cut them out. Cut two paper straws into three sleeves of 5.5 cm and two of 6.5 cm. Cut out the printed side with the scale and keep it as paper.
2. Cut two panels 15 × 13 cm. Lay the printed side along each long edge, trace it and copy the ear line and the cross. The ears stay on the left at both edges.
3. An adult pierces the twelve crosses in the strips and the four in the panels with a pointed skewer over scrap cardboard, cuts off the points and cuts five skewers of 10 cm. The child turns a skewer in every hole until it moves easily.
4. Snip along the ear lines as far as the fold. With the drawn side on top, fold the ears up and the sides down. One panel becomes the base. Run tape under it from one side to the other so the sides cannot spread, and glue the scale to its front side. No glue crosses a fold.
5. Join one end of the green strips across a short sleeve and press clay on both skewer ends. Add the orange strips outside, join the middle with a short sleeve and the lower orange ends with a long one.
6. Join the free green ends between the ears of the base with a short sleeve. Turn the other panel over and join the free orange ends between its ears with a long sleeve. The deck rests on the green ends at the right.
7. Slide the orange foot to 13 cm, press clay behind it and measure from the table to the underside of the deck. Predict the height at 11 and 9 cm, then test. Compare the two rises. Leave the deck empty.

The clay stop holds the foot, so both hands are free for the ruler. The child holds the base while sliding the foot. The simpler start skips the deck. The finished lift needs no tape on the table and can be carried by its base.

## 📐 Geometry

The [model](scripts/scissor_lift.py) uses [nominal centimetre dimensions](dimensions.yaml). The strips measure 16.5 × 2.5 cm and their outer holes are 14 cm apart. Each rounded end is centred on its hole, so a foot touches the base directly below its skewer at every angle. The hole of each ear lies in the middle of a 3 × 2.5 cm flap, 1.25 cm from the fold, which matches the rounded strip end. The scale starts at the hinge, 1.5 cm from the left edge of the base.

The base stands 2.5 cm high. The nominal heights of the underside of the deck are 10.20, 13.66 and 15.72 cm above the table at 13, 11 and 9 cm, so the first move lifts 3.5 cm and the second 2.1 cm. The challenge at 7 cm gives 17.12 cm, a rise of 1.4 cm. A 20 cm ruler covers every setting.

The sleeves set the width. The pairs run 0.20 cm apart, the orange strips pass the ears at 0.15 cm and 1.0 cm of skewer extends beyond each ear for the clay. The clay stops clear the strips of the other pair by at least 2.97 cm. The ears of the base and the deck stay at least 2.70 cm apart. The centre of the deck stays at least 1 cm inside the feet, including at 7 cm.

The model assumes 3 mm cardboard, straight strips and end holes without play. It leaves out clay grip, cardboard bending, friction and sideways wobble. The green strips have 0.65 cm of side play between the ears of the base. These, the family trial and the print trial are pending a physical build.

## 🧰 Supplies and safety

Reuse packaging cardboard and paper straws. Allow an estimated CZK 30–60 for skewers, straws, modelling clay, tape and glue, and CZK 0 for borrowed scissors, wire cutters, a pencil and a ruler. An adult pierces the cardboard with the skewer, cuts off the points and keeps the cut pieces away from eyes. Clay covers every cut end. An adult cuts the strips first when the cardboard is too stiff for the child. Stop if the strips snag or a joint slips. Keep fingers and objects away from the X and the space below the deck. Use an empty deck and keep small parts, including the clay, away from toddlers. The full-size hazard informed the choice to slide the lift by the foot outside the linkage. [JLG 260MRT operation and safety manual, crushing and collision hazards](https://csapps.jlg.com/OnlineManuals/Manuals/JLG/JLG%20Scissor%20Lifts/260MRT/Operation%20Manual/SN%200200000100%20to%200200269760/3121219_J_260MRT_JLG_Operation_English.pdf#page=19) · [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 💡 Background

The middle skewer joins the strips halfway up. The horizontal distance and the height are two perpendicular sides of a triangle whose diagonal stays the same length. When the feet come closer, the strips stand steeper and push the platform up. The end of a nearly flat strip moves mostly upwards, while the end of a steep strip moves mostly sideways, so equal moves of the foot add less and less height. [University of Wyoming description of scissor lifts, p. 4](https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4) · [OpenStax on the Pythagorean theorem](https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem) · [Height calculation for this lift](scripts/scissor_lift.py)

## 🔬 Checked science

- A scissor lift raises its platform with crossed beams that work like scissors.[^1]
- Bringing the feet closer makes the strips stand up and lifts the deck, and the first of two equal moves lifts it more: unable to verify in an outside source. The lab geometry model supports it with nominal heights of 10.20, 13.66 and 15.72 cm.

## 📝 Changelog

- **v5.0** — Rebuild *Cardboard scissor lift* as a free-standing toy: wooden skewer axles in straw sleeves, clay stops, a folded base with the scale and a deck with side rails. A clay stop holds the sliding foot while the child measures. Hide the three heights in the comparison picture. Add a build step, a new template and new drawings. Set the time to 60–105 minutes.
- **v4.0** — Add a simpler start and a link to *Swing-out shelf*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Lift strips and track* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Cardboard scissor lift* and revise the trial instructions.
- **v1.2** — Replace the unavailable scissor lift definition with university safety guidance.
- **v1.2** — Replace inaccessible sources for *Cardboard scissor lift* and update the supporting notes.
- **v1.2** — Add checked-science sources and reword the height-reading steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard scissor lift* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aerial Work Platforms and Scissor Lifts, University of Wyoming Safety Office, p. 4. <https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4>. "the lifting mechanism moves the work platform straight up and down using crossed beams functioning in a scissor-like fashion." Fetched 2026-12-20.
