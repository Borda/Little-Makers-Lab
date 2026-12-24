# ✂️ Cardboard scissor lift

Slide one pair of feet towards the other and compare how much the platform rises for two equal moves. Two green and two orange strips form a double X that stands by itself on four feet. Five paper straws join them. The [hydraulic lift](../hydraulic-lift/) transfers motion with water. The [crank and piston](../piston-crank/) moves a slider by turning a crank. The [swing-out shelf](../sliding-shelf/) follows, where equal strips keep a shelf level.

## 🧪 Family trial

1. Glue the four strips of the sheet to cardboard about 2 mm thick, then cut them out. Cut an 18 × 8 cm platform. Trim five paper straws, 6 mm thick, to 10 cm.
2. An adult pierces the twelve crosses with the tip of a sharp pencil over scrap cardboard. The child pushes the pencil further. The end holes hold a straw but still let it turn, about 6 mm, because the strips swing round the straws taped to the table and the platform. The middle holes are looser, about 7 mm.
3. Push a straw through both ends of the green pair, with 2 cm outside each strip. Hold the orange strips on the outside and push one straw through all four middle holes. Open the X and add the last two straws through the orange ends. Wrap tape around each straw close to the outer strip. Check that the pairs swing like scissors.
4. Tape the track to the table in front of the lift. Stand the green foot at 0 and tape both ends of its straw to the table. Tape the platform to the orange straw directly above it, with 4 cm sticking out on the left. The platform slides on the green ends at the right.
5. Slide the orange foot to 13 cm and measure from the table to the platform. Predict the height at 11 and 9 cm, then test. Compare the two rises. Leave the platform empty.

The fixed foot leaves one hand for sliding and one for the ruler, so the child measures without help.

## 📐 Geometry

The [model](scripts/scissor_lift.py) uses [nominal centimetre dimensions](dimensions.yaml). The strips measure 16.5 × 2.5 cm and their outer holes are 14 cm apart. Each rounded end is centred on its hole, so a foot touches the table directly below its straw at every angle. The nominal platform heights are 7.92, 11.38 and 13.44 cm at 13, 11 and 9 cm, so the first move lifts 3.5 cm and the second 2.1 cm. The challenge at 7 cm gives 14.84 cm, a rise of 1.4 cm. The outer straws clear the strips of the other pair by at least 3.27 cm. The pairs run 0.28 cm apart. Each straw end extends 1.39 cm beyond the outer strip. The centre of the platform stays at least 2 cm inside the feet, including at 7 cm.

The model assumes straight strips and end holes without play. It leaves out tape, cardboard bending, friction and sideways wobble. These, the family trial and the print trial are pending a physical build.

## 🧰 Supplies and safety

Reuse packaging cardboard and paper straws. Allow an estimated CZK 5–20 for straws, tape and glue from household supplies and CZK 0 for borrowed scissors, a pencil and a ruler. There are no metal pins. An adult pierces the cardboard and cuts it first when it is too stiff for the child. Stop if the strips snag or a joint slips. Keep fingers and objects away from the X and the space below the platform. Use an empty platform and keep small parts away from toddlers. The full-size hazard informed the choice to slide the lift by the straw ends outside the linkage. [JLG 260MRT operation and safety manual, crushing and collision hazards](https://csapps.jlg.com/OnlineManuals/Manuals/JLG/JLG%20Scissor%20Lifts/260MRT/Operation%20Manual/SN%200200000100%20to%200200269760/3121219_J_260MRT_JLG_Operation_English.pdf#page=19) · [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 💡 Background

The middle straw joins the strips halfway up. The horizontal distance and the height are two perpendicular sides of a triangle whose diagonal stays the same length. When the feet come closer, the strips stand steeper and push the platform up. The end of a nearly flat strip moves mostly upwards, while the end of a steep strip moves mostly sideways, so equal moves of the foot add less and less height. [University of Wyoming description of scissor lifts, p. 4](https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4) · [OpenStax on the Pythagorean theorem](https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem) · [Height calculation for this lift](scripts/scissor_lift.py)

## 🔬 Checked science

- A scissor lift raises its platform with crossed beams that work like scissors.[^1]
- Bringing the feet closer makes the strips stand up and lifts the platform, and the first of two equal moves lifts it more: unable to verify in an outside source. The lab geometry model supports it with nominal heights of 7.92, 11.38 and 13.44 cm.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Swing-out shelf*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Lift strips and track* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Cardboard scissor lift* and revise the trial instructions.
- **v1.2** — Replace the unavailable scissor lift definition with university safety guidance.
- **v1.2** — Replace inaccessible sources for *Cardboard scissor lift* and update the supporting notes.
- **v1.2** — Add checked-science sources and reword the height-reading steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard scissor lift* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aerial Work Platforms and Scissor Lifts, University of Wyoming Safety Office, p. 4. <https://www.uwyo.edu/safety/_files/docs/plans/aerialscissorlifts.pdf#page=4>. "the lifting mechanism moves the work platform straight up and down using crossed beams functioning in a scissor-like fashion." Fetched 2026-12-20.
