# 🪑 Stool on an uneven floor

Does a small stool rock more on a bump with three legs or four? [Sand foundation](../sand-foundation/README.md) compares sinking into loose ground. This card keeps the floor material and seat the same and compares how the feet meet the floor.

## 🧪 Family trial

Use a dry, level indoor table. Cut two 3 × 3 cm pieces from the same stiff card and tape them into one bump. Use four equal 2 cm cubes. Place the outer face of each cube 1 cm in from its two seat edges. Use folded masking tape above each cube so the feet remain smooth. Mark two press points near the middle of the seat on the front-left to back-right diagonal, 1 cm from centre each. This keeps both points over the three-leg footprint when the front feet are replaced by one in the middle.

Predict for each layout. Start with four legs and no bump. On the other two trials centre the same bump beneath the back left leg. Press the same two marks lightly in turn. Look for an alternating gap beneath the feet. Stop if a joint peels or a piece shifts and reset the setup. Keep the model on the table and keep body weight off it. An adult helps cut stiff board. Use blunt-ended scissors with card that the child can cut without forcing the blades.

Age 7–12 and 20 minutes are estimates. Allow under CZK 50 for tape and reclaimed board. The blocks and tools are assumed to be available or borrowed. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/uneven_stool.py) reads [centimetres](dimensions.yaml). The 10 cm seat has four equal 2 cm cubes with centres 6 cm apart. The square's two diagonal midpoints differ in height by 0.30 cm on the 0.60 cm bump. The model mesh rests on three supports with the remaining foot 0.60 cm above the floor. The unchecked tripod pose has a verified support triangle of 18 cm² with both marks inside. The card treats foot centres as ideal contacts for the explanation.

Card stiffness, tape adhesion and the visibility of the rocking need a physical build and a child trial. Both Czech standalone editions need family print proof.

## 🧻 Toilet-roll stool

The optional [toilet-roll stool sheet](drawings/craft.svg) repeats the same three trials on a taller stool that looks like real furniture. Four empty, uncut toilet-roll tubes from one pack are the legs, so the legs start equal. The card keeps its cube route unchanged. Its last challenge now asks the child to build the roll stool and guess what packing the gap will do, and the card footer links to the sheet.

- Picture 1 checks the legs: the four rolls (about 10 cm tall) stand side by side and a ruler laid across touches all four tops. The hint adds a second check: if the stool already rocks on the flat floor, swap a roll.
- An adult cuts a 14 × 14 cm seat from stiff card and four 6 × 6 cm squares from the full-size outline. Two squares taped together make the bump and two make the packing. The hint says so, and pictures 4 and 6 mark each stack `2×`. The roll stool needs this wider bump because a hollow tube could drop over the card's 3 × 3 cm bump.
- Picture 2 shows the underside of the 14 × 14 cm seat. Leave 1 cm between the outside of each tube and each neighbouring seat edge. The enlarged corner shows how to bend the tape from the tube onto the seat.
- Picture 3 shows the whole stool turning feet down before the child presses the two dots on the same 16 × 16 cm floor. The footprint diagrams in pictures 4 and 5 keep the bump under the back left tube. Remove the front right tube and move the front left tube to the middle of the front edge.
- Picture 6 restores four corner legs and keeps the bump in place. Slide the second stack under the raised front left tube and repeat the presses.
- The drawings use the oblique view mirrored left to right, so the back left roll and its bump stay visible. The rolls are only taped, so they can be moved and the stool reset.

Model results from `make model uneven-stool`. The script builds the level roll stool and its bump on the floor card and hides them from renders, so the opening image is unchanged.

| Roll across (cm) | Roll centres from seat centre (cm) | Gap between rolls (cm) | Card rim round a roll on its square (cm) | Smallest gap from a square to a floor foot (cm) | Gap between bump and packing (cm) | Seat tilt on the bump (°) |
| ---------------- | ---------------------------------- | ---------------------- | ---------------------------------------- | ----------------------------------------------- | --------------------------------- | ------------------------- |
| 4                | 4                                  | 4                      | 1                                        | 3.00                                            | 2                                 | 4.3                       |
| 5                | 3.5                                | 2                      | 0.5                                      | 1.50                                            | 1                                 | 4.9                       |

- The measured gap between each roll and the nearest seat edges is 1 cm, every roll foot rests on the floor card and the seat top stands 10.3 cm above the floor for 10 cm rolls.
- With the bump under the back left roll, the front left foot stays 0.6 cm off the plane through the other three. A packing square as thick as the bump brings all four feet back into one plane. Three rolls always define a plane, and both dots stay inside their footprint.
- Both squares and all rolls stay on the 16 × 16 cm floor card.

This is a geometry check. The roll length and diameter range are design assumptions, not measured local rolls, and only rolls from one pack are assumed equal. Tape strength on a 10 cm leg, seat sag and how visibly the taller stool rocks still need a physical build and a child trial. Bottle-cap legs were not pursued, and cap sizes were not measured. The reused rolls, card and existing tape keep the material within the card's estimate of under CZK 50. No prices have been checked.

## 📚 Sources

- [University of Regina, Math Central, A three-legged stool](https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html) explains the support plane and the need to keep weight above the support triangle. The model uses a reproducible bump and two press marks to isolate rocking.
- Use rounded tips. Adult help covers the stiff card used here.

## 🔬 Checked science

- A three-legged stool always finds a stable position: any third leg of reasonable length touches the floor at one point of the rocking.[^1]
- With four legs and a raised bump, the fourth leg raises another leg off the floor, so the stool wobbles.[^2] The source also says the weight must sit over the triangle of the three feet, so the card keeps the press dots inside it.
- A camera tripod uses the same three-leg principle.[^3]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Stool on a bump* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll stool*, with numbered pictures, adult marks and a print-size check, and adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and correct the dot positions and the rocking challenge.
- **v1.0** — Introduce *Stool on a bump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "any third leg (of a reasonable length) will contact the floor at exactly one of the positions as it pivots about the line." Fetched 2026-12-15.

[^2]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "(or the floor has a raised bump) then placing in the fourth leg will have to raise one of the other legs off the floor" Fetched 2026-12-15.

[^3]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "The same principle explains why a photographer uses a tripod" Fetched 2026-12-15.
