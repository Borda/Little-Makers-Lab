# ⚙️ Forwards and backwards

Turn the same blue cardboard gear a quarter-turn in both trials. First let it drive the orange gear directly. Then move orange one position along and put green in between. Observe orange from above and record its direction twice in each setup. Equal gears reverse direction at every contact, so one contact gives opposite directions and two contacts give the same direction. [Science Playground gear train](https://science-playground.com/exhibits/me-gears)

## 📐 Geometry

The [model](scripts/gear_direction.py) and [full-size drawing generator](scripts/gear_drawings.py) share a twelve-tooth [profile](dimensions.yaml) with a 25° pressure angle, 6 cm pitch diameter and 7 cm tip diameter. The axes are 6 cm apart at each contact. The nominal tip-to-root clearance is 0.13 cm. The calculated flank contact ratio is 1.32. The outlines clear each other at 61 sampled positions across a tooth period, midway through the backlash. The same geometry applies to both contacts of the three-wheel train. The 0.75 cm gear bore clears the 0.6 cm paper axle, with 1.6 cm of axle above the gear. [KHK pressure angle guidance](https://www.khkgears.us/media/1213/understand-the-choice-of-pressure-angle-in-the-design-of-spur-or-helical-gearing.pdf)

Press the clay stands to a level table before comparing. Keep the tape-free bearing faces flat and cut the teeth to the printed line. The first physical trial should check cut tolerance, axle tilt, how well the clay grips the table and whether the teeth mesh smoothly. Print the template at actual size and measure the 5 × 5 cm square before tracing. Print, physical and child trials are pending.

## 🧰 Supplies and safety

Reuse 2 mm smooth packaging card, one paper straw and a little modelling clay. Allow an estimated CZK 10–40 for household consumables and borrow scissors and a ruler. An adult helps cut teeth, opens the holes over a cutting mat and puts scissors away before testing. Keep fingers on the flat faces, keep loose pieces away from toddlers and stop if gears jam. [Health Canada toy safety tips](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html)

## 🔬 Checked science

- Two meshed gears turn in opposite directions.[^1]
- A tooth of one gear pushes the tooth of its neighbour at the point where they touch.[^2]
- Each pair of external gears in contact reverses the direction, so a middle gear reverses it twice and the end gears turn the same way.[^3] The source gives this as a rule for gear trains. The card applies it to three equal external gears in a row.

## 📝 Changelog

- **v1.1** — Add checked-science sources and clarify the gear turning direction instructions.
- **v1.0** — Introduce *Forwards and backwards* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 11.2 Belt- and Gear-Driven Systems, Engineering LibreTexts (Mechanics Map). <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_Map_(Moore_et_al.)/11:_Rigid_Body_Kinematics/11.2:_Belt-_and_Gear-Driven_Systems>. "meshed gears rotate in opposite directions (if one gear rotates clockwise, the other will rotate counterclockwise)" Fetched 2026-12-15.

[^2]: Chapter 7 Gears, Mechanisms course material, Carnegie Mellon University. <https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt7.html>. "Tooth profile 1 drives tooth profile 2 by acting at the instantaneous contact point K." Fetched 2026-12-15.

[^3]: Chapter 7 Gears, Mechanisms course material, Carnegie Mellon University. <https://www.cs.cmu.edu/~rapidproto/mechanisms/chpt7.html>. "mth power of "-1" to the general velocity ratio. Where m is the number of pairs of external contact gears" Fetched 2026-12-15.
