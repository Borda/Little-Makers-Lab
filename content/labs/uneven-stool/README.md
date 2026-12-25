# 🪑 Stool on an uneven floor

Does a small stool rock more on a bump with three legs or four? [Sand foundation](../sand-foundation/README.md) compares sinking into loose ground. This card keeps the table and the seat the same and compares how the feet meet the surface.

## 🧪 Family trial

Use a flat, dry indoor table. The [template](drawings/craft.svg) gives a 10 × 10 cm seat with five slits, two 3 × 3 cm squares and four equal legs. The child glues the seat and squares on stiff card and the legs on thin card, such as a cereal box. Glue stays off the dashed lines, because two glued layers fold badly. An adult cuts the seat, the slits and the squares with a knife on a cutting board. The child cuts the legs with scissors.

Each leg folds along its middle to a right angle with the coloured side out. Its tab goes up through a corner slit until the leg rests against the seat. Pressing the seat on the flat table evens out the legs before the tabs are folded over and taped. The two squares taped together make the bump.

The three-legged stool uses the same seat and the same legs. The child takes out both front legs and pushes one of them into the fifth slit, in the middle of the front edge. The back legs, the bump and the dots stay the same, so only the number and place of the front legs change.

The two dots lie on the middle line, 2 cm in front of and behind the centre, on opposite sides of both diagonals. The four-legged stool therefore rocks with the bump under any leg. Both dots also stay over the footprint of the three legs.

Write a guess for each layout. Press each dot lightly three times with four legs on the flat table, then with the bump under the back left leg, then on three legs with the bump in the same place. Watch for a foot that lifts. Stop if a leg comes loose and tape it on again. Keep the model on the table. Nobody sits or stands on it.

The first challenge lets the child choose the corner for the bump. In the second, stacked scraps under the hanging leg stop the rocking when they match the height of the bump. The easier start uses four equal cubes instead of the folded legs. The [construction pages](langs/cs.yaml) show eight stages and two likely faults, a leg that sits too high in its slit and a bump that is not under the leg.

Age 7–12 and 30–65 minutes are estimates. The time covers gluing, cutting, all three trials and tidying up. Cutting stiff card is the only adult job. Allow under CZK 50 for glue, tape and reclaimed board. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/uneven_stool.py) reads [centimetres](dimensions.yaml). Results from `make model uneven-stool`:

- The seat has 2.2 cm of card between its two nearest slits and 1 cm from each slit to the seat edge.
- Each 1.6 cm tab passes a 1.8 cm slit and leaves 1.2 cm to fold over the 0.3 cm seat.
- The bump is 0.6 cm high. It leaves 1.1 cm around a foot and 5.3 cm to the next foot.
- With four legs and the bump under any one of them, a corner of the seat travels 0.83 cm between the two dots and a foot hangs up to 0.6 cm above the table.
- With three legs and the bump under any one of them, the seat does not move and no foot hangs.
- Both layouts stand still on the flat table.
- The opening picture shows the level stool with the loose bump beside it, so it does not give the answer away.

The model treats the seat and legs as stiff. Bending of the card, the hold of the tape, sliding feet and the visibility of the rocking need a physical build and a child trial. Both Czech standalone editions need family print proof.

## 📚 Sources

- [University of Regina, Math Central, A three-legged stool](https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html) explains the support plane and the need to keep weight above the support triangle. The model uses a reproducible bump and two press marks to isolate rocking.
- An adult cuts the stiff card used here.

## 🔬 Checked science

- A three-legged stool always finds a stable position: any third leg of reasonable length touches the floor at one point of the rocking.[^1]
- With four legs and a raised bump, the fourth leg raises another leg off the floor, so the stool wobbles.[^2] The source also says the weight must sit over the triangle of the three feet, so the card keeps the press dots inside it.
- A camera tripod uses the same three-leg principle.[^3] The chapter reading uses this example.

## 📝 Changelog

- **v5.0** — Turn *Stool on a bump* into a printed seat with five slits and four folded legs that push in. Use the same legs for the stool with three legs. Replace the optional toilet-roll stool with a full-size template and extend the picture guide to 8 steps. Set the time to 30–65 minutes.
- **v4.0** — Add a simpler start and a link to *Paper columns*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Stool on a bump* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll stool*, with numbered pictures, adult marks and a print-size check, and adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources and correct the dot positions and the rocking challenge.
- **v1.0** — Introduce *Stool on a bump* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "any third leg (of a reasonable length) will contact the floor at exactly one of the positions as it pivots about the line." Fetched 2026-12-15.

[^2]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "(or the floor has a raised bump) then placing in the fourth leg will have to raise one of the other legs off the floor" Fetched 2026-12-15.

[^3]: A three legged stool, Math Central, University of Regina. <https://mathcentral.uregina.ca/qq/database/qq.09.00/teri1.html>. "The same principle explains why a photographer uses a tripod" Fetched 2026-12-15.
