# 🪑 Stool on an uneven floor

Does a small stool rock more on a bump with three legs or four? [Sand foundation](../sand-foundation/README.md) compares sinking into loose ground. This card keeps the table and the seat the same and compares how the feet meet the surface.

## 🧪 Family trial

Use a flat, dry indoor table. The child draws a 10 × 10 cm seat and two 4 × 4 cm squares on stiff card, and an adult cuts them out. The two small squares taped together make the bump. Four equal 2 cm cubes are the legs. Place the outer face of each cube 1 cm from both seat edges and tape its front and back to the seat, so the feet stay smooth.

Draw a line down the middle of the seat from front to back and make two dots on it, 35 mm from the front and back edges. The dots lie on opposite sides of both diagonals. The four-legged stool therefore rocks with the bump under any leg, even when the child turns the stool. Both dots also stay over the footprint of the three legs. An earlier version placed the dots on one diagonal, where a bump under another corner showed no rocking.

Write a guess for each layout. Press each dot lightly three times with four legs on the flat table, then with the bump under the back left leg. Replace the two front legs with one in the middle and repeat with the bump in the same place. Watch for a foot that lifts. Stop if a leg comes loose and tape it on again. Keep the model on the table. Nobody sits or stands on it.

The first challenge lets the child choose the corner for the bump. In the second, stacked scraps under the hanging leg stop the rocking when they match the height of the bump. The [construction pages](langs/cs.yaml) show seven stages and two likely faults, a cube taped on crooked and a bump that is not under the leg.

Age 7–12 and 20 minutes are estimates. Cutting stiff card is the only adult job. Allow under CZK 50 for tape and reclaimed board. The blocks and tools are assumed to be available or borrowed. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/uneven_stool.py) reads [centimetres](dimensions.yaml). Results from `make model uneven-stool`:

- The 10 cm seat has four equal 2 cm cubes with centres 6 cm apart.
- The bump is 0.60 cm high. The two diagonal midpoints of the feet then differ in height by 0.30 cm, so four feet cannot all rest at once. The model checks a hidden pose with two feet on the table, one on the bump and the last 0.60 cm above the table.
- The three-legged footprint is 18 cm² and holds both dots. Each dot is 35 mm from its edge and 1.06 cm from either diagonal.
- The 4 cm bump leaves 1 cm around the cube and 3 cm to the nearest foot on the table.
- The opening picture shows the level stool with the loose bump beside it, so it does not give the answer away.

The card treats foot centres as ideal contacts for the explanation. Card stiffness, tape adhesion and the visibility of the rocking need a physical build and a child trial. Both Czech standalone editions need family print proof.

## 🧻 Toilet-roll stool

The optional [toilet-roll stool sheet](drawings/craft.svg) repeats the same three trials on a taller stool that looks like real furniture. Four empty, uncut toilet-roll tubes from one pack are the legs, so the legs start equal. The card is complete without it.

- Picture 1 checks the legs. The four rolls, about 10 cm tall, stand side by side and a ruler laid across touches all four tops. If the stool rocks on the flat table, swap a roll.
- An adult cuts a 14 × 14 cm seat from stiff card and four 6 × 6 cm squares from the full-size outline. Two squares taped together make the bump and two make the packing. The roll stool needs this wider bump because a hollow tube could drop over the 4 × 4 cm bump of the card.
- Picture 2 shows the underside of the seat. Leave 1 cm between the outside of each tube and each neighbouring seat edge. Tape each tube at the front and back.
- Picture 3 turns the stool feet down. The dots are on the middle line, 55 mm from the front and back edges.
- The footprints in pictures 4 to 6 show the legs from above. Picture 4 puts the bump under the back left tube. Picture 5 replaces both front tubes with one in the middle. Picture 6 restores four legs and slides the packing under the front left tube.

The same model run checks the roll stool on the table and hides it from renders.

| Roll across (cm) | Roll centres from seat centre (cm) | Gap between rolls (cm) | Card rim round a roll on its square (cm) | Smallest gap from a square to a foot on the table (cm) | Gap between bump and packing (cm) | Seat tilt on the bump (°) |
| ---------------- | ---------------------------------- | ---------------------- | ---------------------------------------- | ------------------------------------------------------ | --------------------------------- | ------------------------- |
| 4                | 4                                  | 4                      | 1                                        | 3.00                                                   | 2                                 | 4.3                       |
| 5                | 3.5                                | 2                      | 0.5                                      | 1.50                                                   | 1                                 | 4.9                       |

- The measured gap between each roll and the nearest seat edges is 1 cm, every roll foot rests on the table and the seat top stands 10.3 cm above it for 10 cm rolls.
- With the bump under the back left roll, the front left foot stays 0.6 cm off the plane through the other three. A packing square as thick as the bump brings all four feet back into one plane. Three rolls always define a plane, and both dots stay inside their footprint.

This is a geometry check. The roll length and diameter range are design assumptions, not measured local rolls, and only rolls from one pack are assumed equal. Tape strength on a 10 cm leg, seat sag and how visibly the taller stool rocks still need a physical build and a child trial. The reused rolls, card and existing tape keep the material within the card's estimate of under CZK 50. No prices have been checked.

## 📚 Sources

- [University of Regina, Math Central, A three-legged stool](https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html) explains the support plane and the need to keep weight above the support triangle. The model uses a reproducible bump and two press marks to isolate rocking.
- An adult cuts the stiff card used here.

## 🔬 Checked science

- A three-legged stool always finds a stable position: any third leg of reasonable length touches the floor at one point of the rocking.[^1]
- With four legs and a raised bump, the fourth leg raises another leg off the floor, so the stool wobbles.[^2] The source also says the weight must sit over the triangle of the three feet, so the card keeps the press dots inside it.
- A camera tripod uses the same three-leg principle.[^3] The chapter reading uses this example.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Paper columns*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Stool on a bump* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll stool*, with numbered pictures, adult marks and a print-size check, and adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and correct the dot positions and the rocking challenge.
- **v1.0** — Introduce *Stool on a bump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "any third leg (of a reasonable length) will contact the floor at exactly one of the positions as it pivots about the line." Fetched 2026-12-15.

[^2]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "(or the floor has a raised bump) then placing in the fourth leg will have to raise one of the other legs off the floor" Fetched 2026-12-15.

[^3]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "The same principle explains why a photographer uses a tripod" Fetched 2026-12-15.
