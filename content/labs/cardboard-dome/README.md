# 🏛️ Cardboard dome

Will a block stay on the crown of a hollow cardboard shell? The [block arch](../block-arch/README.md) shows a row of wedges. This two-tier shell carries a crown on four folded sides with no central prop.

## 🧪 Family trial

Use thin, clean card that can be folded by hand, such as a cereal box. On each panel, centre the 18, 12 and 4 cm lines on the same axis. Leave 5 cm between consecutive lines, join their ends, and cut out the outline. Bend gently along the middle line. Hold the four panels in a closed ring while taping the corner seams. Tape all four short edges to the 4 cm crown. Check that the four long edges sit flat on the table and that the crown stays level without a hand underneath.

Work indoors away from the table edge. An adult cuts the card and helps hold the panels. The child puts the same foam block in the same position for 3 seconds per trial. Record whether it stayed up. Stop immediately if a joint peels, a panel buckles or the block slips. The last challenge moves on to the [toilet-roll dome](#-toilet-roll-dome).

Ages 8–12 and 35 minutes are estimates. Allow under CZK 50 for tape and reclaimed card. Assume borrowed scissors, ruler, pencil and foam block. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/cardboard_dome.py) builds an 18 cm square footprint, a 12 cm shoulder and a 4 cm crown. Two 5 cm slants rise 4 cm and 3 cm respectively. Blender checked the four folds, eight tier corner seams, four crown joins and the contact of the 2.8 cm test block on the crown at 7 cm. Card edges are idealised at their outer surfaces. Tape adhesion, crease stiffness, load-bearing and print and child trials remain unverified.

## 🧻 Toilet-roll dome

The optional [toilet-roll dome sheet](drawings/craft.svg) adds a 3D dome built from ten rings and turns the yes-or-no test into a count. The card route is unchanged. Its last challenge now asks the child to build the roll dome and guess which dome holds more blocks, and the card footer links to the sheet.

- The sheet prints a 16 × 3 cm marking band, a 6 × 6 cm crown plate with a centre cross and the 5 × 5 cm calibration square at full size. An adult cuts out the band and the plate, and the adult symbol sits beside each pair of scissors. The child wraps the band round a roll and draws three lines 3 cm apart, moving the band up to the last line each time. Picture 1 shows the band on the roll, the two later lines at 6 and 9 cm and the count of four rolls. An adult cuts four rolls of the same size into twelve rings, which leaves two spares. Picture 2 shows the adult symbol beside the scissors.
- Tier 1 is six rings set round a seventh ring in the middle, taped outside at each of the six joints. The middle ring is then lifted out and becomes the crown. Tier 2 is three rings taped into a clover at their three joints. The clover sits on tier 1 so that each ring bridges a gap, and the crown ring sits in the middle of the clover. The plate goes on the crown ring.
- The fair test uses the same rule on both domes: matching blocks, one at a time, centred in a single stack on the plate's centre cross, 3 s after each block, up to five. Stop when a joint peels, a panel buckles or the crown sinks, and record the last count that held. If the stack of blocks topples while the dome keeps its shape, that is not a dome failure. Record the count before it and try again.
- Tape only. Hot glue would make the tiers permanent and would add an adult-only step at every joint, so the sheet leaves it out. The tiers lift apart for a reset.

Model results from `make model cardboard-dome`. The script builds the ring dome beside the card dome and hides it from renders, so the opening image is unchanged. Rims are treated as thin circles, and each tier as one taped piece.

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

- [IEEE TryEngineering, Design a Dome](https://tryengineering.org/resource/lesson-plan/design-dome/) tests a dome under a load at its top. This activity uses a folded faceted shell and a single light block.
- [Auroville Earth Institute, Stability Notions](https://dev.earth-auroville.com/stability-notions/) describes load transfer from crown toward base in domes. The shell here makes the four paths visible and provides no quantitative analogy to masonry.
- An adult does all cutting in this activity.

## 🔬 Checked science

- A dome carries its weight down along its sloping shell, and it also pushes outward at the base.[^1] The cardboard shell is a light folded model, so it shows the path of the weight but not how masonry works, and the table, tape and friction hold the base in place.
- Every dome has an outward push at the base that has to be balanced.[^2]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Cardboard dome* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll dome*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.2** — Shorten the steps and reason, and add checked-science sources on dome thrust.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard dome* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Stability Notions, Auroville Earth Institute. <https://dev.earth-auroville.com/stability-notions/>. "the dome’s thrust is also the resultant of its weight and the horizontal thrust of the basic arch section" Fetched 2026-12-15.

[^2]: Stability Notions, Auroville Earth Institute. <https://dev.earth-auroville.com/stability-notions/>. "there will always be a thrust in arches, vaults and domes" Fetched 2026-12-15.
