# 🍯 Colours in syrup

The child watches coloured syrup dots stretch when they turn a cup and sees how much of the motion reverses. Unlike [Sugar layers](../sugar-layers/README.md), this demonstration compares two opposite slow turns of the same vessel.

## 🧪 Family trial

Use clear straight-sided kitchen vessels of approximately 8 cm inside and 7 cm outside diameter. Check the actual side gap with the bottom spacer in place. Centre the turning cup with a cardboard collar on the wider rim. The hole should clear the inner cup by about 2 mm in diameter. Tape the outer cup to a rimmed tray. Place a clean low cap under the inner cup and weigh the inner cup down with 6 cm of cold water. Press it gently to check that it stays seated and turns freely in the syrup. Stop if it lifts, rubs, tips or shifts the outer cup.

Mix two separate teaspoons of syrup with contrasting food dyes. Add compact dots below the surface with 3 mm or narrower plastic pipette tips. Leave both dots well apart. Check the view through the side against a dry square grid behind the cups. Turn the inner cup through one quarter turn in 10 seconds, wait 5 seconds and sketch. Turn back to the original mark in 10 seconds, wait 5 seconds and sketch again. Keep the outer cup fixed. For a second test, wash both cups and use fresh room-temperature syrup with fresh dots. With a friend, one person can turn and the other count the seconds and observe. Stop to wipe spills. Keep the syrup cool and discard it after the trial.

Estimated CZK 40–120 for syrup and dye used, with reused cups, cap, card and tray. Confirm the availability of matching clear cups and narrow pipettes. The article demonstrations use laboratory Couette cells. This simpler household adapter requires a trial to confirm that the ballast, centring, syrup and dot placement produce a visible return. The extent of any return is the result.

## 📐 Geometry

The [model](scripts/colours_in_syrup.py) checks a 5 mm nominal radial gap. The minimum model gap is 4.2 mm within the collar's allowed play. A 3 mm pipette tip can pass when the collar is off. The liquid is 4 cm deep, the support lifts the inner cup base by 8 mm and the inner cup projects above the collar. The two markers are starting positions only. Reversible flow and stable centring in a real pair of cups remain unverified.

## 🔬 Checked science

- Friction at the turning wall drags the syrup next to it, and adjacent layers move at different speeds. A spoon in thick syrup can drag adjacent syrup in the same way.[^1]
- With a viscous liquid and a sufficiently slow reverse turn, dye in concentric cylinders can come back towards its original shape. The source apparatus is more precise than these cups.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Colours in syrup* and revise the trial heading.
- **v1.0** — Introduce *Colours in syrup* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: Viscosity and Laminar Flow, OpenStax. <https://openstax.org/books/college-physics/pages/12-4-viscosity-and-laminar-flow-poiseuilles-law>. "Each successive layer from the top down exerts a force on the one below it, trying to drag it along". Fetched 2026-12-20.

[^2]: Laminar Flow, Harvey Mudd College. <https://math.hmc.edu/jacobsen/demolab/laminar-flow-2/>. "Then the cylinder is rotated the same amount counterclockwise and the drop reappears, back in the same shape!" Fetched 2026-12-20.
