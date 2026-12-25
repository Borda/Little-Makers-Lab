# 🏛️ Cardboard dome

How many corners at the table need tape before a hollow cardboard shell holds a stack of five blocks? The [block arch](../block-arch/README.md) shows a row of wedges. This two-tier shell carries a crown on four folded sides with no central prop.

## 🧪 Family trial

The child draws, traces and cuts everything from thin, clean card that folds by hand, such as a cereal box. An adult watches the cutting and steadies the sides for one taping step.

- **Draw one side.** Start in a corner of the card with a rectangle 18 × 10 cm and a line halfway up. Mark 7 cm in from both ends of the top line and 3 cm in from both ends of the middle line. Join the marks. This gives widths of 18, 12 and 4 cm without finding a centre. Two sides fit on one A4 piece, and the 4 × 4 cm square fits beside them.
- **Fold over the table edge.** The drawn line faces up on the table edge, so every fold goes the same way. Five full bends turn the crease into a soft hinge. A stiff crease can hold the sides up by itself and hide the difference between the trials.
- **Tape flat.** The four short edges meet the square on the table, so nobody has to hold four loose parts. Lift the square, let the sides hang and tape the four corners between the square and the fold.
- **Compare 0, 2 and 4 taped corners at the table.** Stack matching blocks in the middle of the crown, 3 s for each, five at most. Record the last count that held before a corner opened. If only the tower of blocks falls, build it again. Each corner gets 5 cm of tape. The child chooses which two corners to tape, and the 7–9 challenge tries another pair.

The opening picture shows the shell ready for the first trial, with loose corners at the table and the blocks waiting beside it. It gives no result away.

The [model](scripts/cardboard_dome.py) builds an 18 cm square footprint, a 12 cm shoulder and a 4 cm crown. Two 5 cm slants rise 4 cm and 3 cm respectively. Blender checked the four folds, four upper and four lower corner seams, four crown joins and a centred stack of five 2.8 cm blocks from the crown at 7 cm up to 21 cm. Card edges are idealised at their outer surfaces. The model does not move, so it does not show how far loose corners spread. Tape adhesion, crease stiffness, friction at the table, the counts in the three trials and print and child trials remain unverified.

## 🧻 Toilet-roll dome

The optional [toilet-roll dome sheet](drawings/craft.svg) adds a 3D dome built from ten rings. The challenge for ages 10–12 asks how many millimetres each dome sinks under five blocks, and the card footer links to the sheet.

- The sheet prints a 16 × 3 cm marking band, a 6 × 6 cm crown plate with a centre cross and the 5 × 5 cm calibration square at full size. The child cuts out the paper band and plate. Their sizes follow the roll and the ring height, so they are not enlarged. The child wraps the band round a roll and draws three lines 3 cm apart, moving the band up to the last line each time. Picture 1 shows the band on the roll, the two later lines at 6 and 9 cm and the count of four rolls. An adult cuts four rolls of the same size into twelve rings, which leaves two spares. Picture 2 shows the adult symbol beside the scissors.
- Tier 1 is six rings set round a seventh ring in the middle, taped outside at each of the six joints. The middle ring is then lifted out and becomes the crown. Tier 2 is three rings taped into a clover at their three joints. The clover sits on tier 1 so that each ring bridges a gap, and the crown ring sits in the middle of the clover. The plate goes on the crown ring.
- The fair test uses the same rule on both domes: matching blocks, one at a time, centred in a single stack on the plate's centre cross, 3 s after each block, up to five. Stop when a joint peels, a panel buckles or the crown sinks, and record the last count that held. The child measures the height of each dome from the table to its top before the first block and again at the end, and writes the difference in millimetres in the box beside the dome in picture 6. If the stack of blocks topples while the dome keeps its shape, that is not a dome failure. Record the count before it and try again.
- Tape only. Hot glue would make the tiers permanent and would add an adult-only step at every joint, so the sheet leaves it out. The tiers lift apart for a reset.

Model results from `make model cardboard-dome`. The script builds the ring dome beside the card dome and hides it from the opening render. Rims are treated as thin circles, and each tier as one taped piece.

| Check                                            | Rolls 4 cm across | Rolls 5 cm across |
| ------------------------------------------------ | ----------------- | ----------------- |
| Width at the table (cm)                          | 12.00             | 15.00             |
| Height to the top of the plate (cm)              | 9.045             | 9.045             |
| Rim crossing points under tier 2 / tier 3        | 12 / 6            | 12 / 6            |
| Card left round the crown ring on the plate (cm) | 1.00              | 0.50              |
| Marking band overlap after one turn (cm)         | 3.43              | 0.29              |

- Supply: 3 rings of 3 cm per 10 cm roll, so 4 rolls for 10 rings in tiers of 6, 3 and 1, with 9 taped joints.
- Every ring in a tier touches its neighbours, and every upper ring stands on the rims of two rings below it, or three for the crown.
- With the crown on top, the crown presses on each clover ring nearer the middle than the points where that ring rests on tier 1, so a loose clover ring would tip inward. Taped into one piece, the clover carries the crown, and the crown carries the plate, without tipping. This is why each tier is taped before stacking.
- The layout scales with the roll diameter, so it closes for any one size. Rolls of different sizes in the same dome leave gaps, which is why the sheet asks for matching rolls.
- A stack of five 2.8 cm blocks is 14 cm tall on the 6 cm plate.

This is a geometry check. Tape adhesion, friction between the tiers, crushing of the ring walls and how many blocks either dome holds still need a physical build and a child trial. Light blocks may never make the ring dome fail, so the count may stop at five on that dome. The model predicts no winner. Estimated material cost is the existing tape and reused rolls, within the under CZK 50 estimate. No prices have been checked. The full-size parts use the values in `dimensions.yaml` and must be redrawn if they change.

## 📚 Sources

- [IEEE TryEngineering, Design a Dome](https://tryengineering.org/resource/lesson-plan/design-dome/) tests a dome under a load at its top. This activity uses a folded faceted shell and up to five light blocks.
- [Auroville Earth Institute, Stability Notions](https://dev.earth-auroville.com/stability-notions/) describes load transfer from crown toward base in domes. The shell here makes the four paths visible and provides no quantitative analogy to masonry.
- The child cuts thin card and paper with scissors while an adult watches. An adult cuts the toilet rolls.

## 🔬 Checked science

- A dome carries its weight down along its sloping shell, and it also pushes outward at the base.[^1] The cardboard shell is a light folded model, so it shows the path of the weight but not how masonry works, and the table, tape and friction hold the base in place.
- The outward push at the base has to be held by something. In the shell the taped corners tie neighbouring sides together, as a tension tie does.[^3] With loose corners only the crease and friction resist. The card says that the top sinks less, not that a taped shell never sinks.
- The stepladder is a thing to look at, not a claim. The child finds what joins its two legs.
- Every dome has an outward push at the base that has to be balanced.[^2]

## 📝 Changelog

- **v4.1** — Clarify the household build. Correct the English wording of the question, the explanation, the adult help and the challenges. Redraw the household build pictures.
- **v4.0** — Add a simpler start and a link to *Triangle dome*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Cardboard dome* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll dome*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.2** — Shorten the steps and reason, and add checked-science sources on dome thrust.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard dome* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Stability Notions, Auroville Earth Institute. <https://dev.earth-auroville.com/stability-notions/>. "the dome’s thrust is also the resultant of its weight and the horizontal thrust of the basic arch section" Fetched 2026-12-15.

[^3]: Stability Notions, Auroville Earth Institute. <https://dev.earth-auroville.com/stability-notions/>. "which must be balanced through the use of buttresses, tension ties/ tie rods and/ or ring beams" Fetched 2026-12-23.

[^2]: Stability Notions, Auroville Earth Institute. <https://dev.earth-auroville.com/stability-notions/>. "there will always be a thrust in arches, vaults and domes" Fetched 2026-12-15.
