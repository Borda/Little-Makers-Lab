# 🍯 Colours in syrup

The child watches coloured syrup dots stretch when they turn a cup and sees how much of the motion reverses. Unlike [Sugar layers](../sugar-layers/README.md), this demonstration compares two opposite slow turns of the same vessel.

## 🧪 Family trial

Use clear straight-sided kitchen vessels of approximately 8 cm inside and 7 cm outside diameter. The wide one is 6 cm tall and the narrow one 8 cm, so its top stands above the card and can be turned. A child of 10 or older can do the whole activity. Fold a 12 cm square of thin card along its diagonal, so the round hole needs no blade. The hole should clear the narrow cup by about 2 mm in diameter. The card rests on the wide rim, taped to it from below on both sides, keeps the narrow cup in the middle and carries the start and quarter marks. Its small window lets a dropper reach the gap, so the card stays in place when the dots go in.

Tape the wide cup to a rimmed tray and stick a low cap in the middle of its base. Pour the syrup first, up to a line 15 mm above the tray, and then lower the narrow cup with 6 cm of cold water onto the cap. The narrow cup pushes the syrup up the gap, which avoids pouring thick syrup into a 5 mm space. Stop if the narrow cup lifts, rubs or tips, or if the wide cup shifts. Water in the narrow cup bends the view of anything behind it, so the squares sit on a paper strip at the front of the wide cup.

Mix a little syrup with red dye on one spoon and with blue on the other. Press compact dots below the surface with narrow plastic droppers, red 1 cm deep above square 2 and blue 2 cm deep above square 4. The two depths keep the trails apart. Turn the narrow cup a quarter to the right in 10 seconds, wait 5 seconds and read the first and last square under the trail. Turn back in 10 seconds, wait 5 seconds and read again. Keep the wide cup fixed. For another trial, wash both cups and use clean syrup at room temperature. Stop to wipe up spills. Keep the syrup cool and discard it after the trial.

One run takes about 65 ml of syrup, so 150 ml covers two runs. Estimated CZK 40–120 for syrup and dye used, with reused cups, cap, card and tray. Confirm the availability of matching clear cups and narrow droppers. The article demonstrations use laboratory Couette cells. This simpler household adapter requires a trial to confirm that the ballast, centring, syrup, pouring order and dot placement produce a visible return. The extent of any return is the result.

## 📐 Geometry

The [model](scripts/colours_in_syrup.py) checks a 5 mm nominal radial gap. The minimum gap is 4.2 mm within the card's allowed play, which a 3 mm dropper tip can pass. A pour line at 15 mm raises the syrup to 3.8 cm once the narrow cup sits on its 8 mm cap. A millimetre of error at the line moves that level by about 4 mm. The 6 cm of water weighs about 214 g against 164 g of displaced syrup for an assumed syrup density of 1.42 g/cm³, so the cup should stay down. The window opens over the whole gap and both dots lie below it. The two markers are starting positions only. Reversible flow and stable centring in a real pair of cups remain unverified.

## 🔬 Checked science

- Friction at the turning wall drags the syrup next to it, and adjacent layers move at different speeds. A spoon in thick syrup can drag adjacent syrup in the same way.[^1]
- With a viscous liquid and a sufficiently slow reverse turn, dye in concentric cylinders can come back towards its original shape. The source apparatus is more precise than these cups.[^2]

## 📝 Changelog

- **v3.1** — Correct the English wording of the supplies and building steps 1 and 3. Redraw the opening picture, the troubleshooting pictures, the walkthrough and building pictures 6, 8, 9, 10 and 11.
- **v3.0** — Add a simpler start and a link to *Hydraulic lift*. Set the time to 50 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 11 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Colours in syrup* and revise the trial heading.
- **v1.0** — Introduce *Colours in syrup* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Viscosity and Laminar Flow, OpenStax. <https://openstax.org/books/college-physics/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law>. "Each successive layer from the top down exerts a force on the one below it, trying to drag it along". Fetched 2026-12-23.

[^2]: Laminar Flow, Harvey Mudd College. <https://math.hmc.edu/jacobsen/demolab/laminar-flow-2/>. "Then the cylinder is rotated the same amount counterclockwise and the drop reappears, back in the same shape!" Fetched 2026-12-23.
