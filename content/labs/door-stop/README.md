# 🚪 Adjustable doorstop

Use a cardboard tabletop door to compare the perpendicular gap from its free edge to the closed-door line. Keep the same door, hinge and figure for all three trials. Move the same cube along a line 4 cm from the closed position, using the corner shown in the drawing every time. Tape the cube down at each mark. Try whether the figure's widest part fits through the measured opening. A flat 5 cm-wide card cut into a figure works in place of a toy. Stop if the hinge loosens or the box moves. Allow CZK 0–10 for reused card and tape. Borrow scissors, a ruler and a 2 cm cube.

## 📐 Model

The [scene](scripts/door_stop.py) measures a 12 × 7 cm leaf with a single vertical hinge axis. At the 5, 8 and 11 cm marks, the leading face meets the cube at radii of 6.40, 8.94 and 11.70 cm. Free-edge gaps measure 7.50, 5.37 and 4.10 cm from the closed line. Those gaps can be estimated with right-triangle ratios using the unchanged 4 cm offset. [OpenStax, right-triangle trigonometry](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry)

The render shows the 8 cm setup. The Blender scene checks first corner contact, vertical overlap and the free-edge gap. Card stiffness, tape hinge slop, installation, actual figure passage, print quality and child-led use need a physical trial.

## 🔬 Checked science

- The free-edge gap follows from the sides of a right triangle (door length, offset and the cube corner), which is what the radii and gaps in the model use.[^1] The model treats the door as a rigid leaf with a perfect hinge, so real card and tape hinges give slightly different gaps.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Adjustable doorstop* and revise the trial instructions.
- **v1.1** — Add checked-science sources behind the trigonometry claim.
- **v1.0** — Introduce *Adjustable doorstop* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Right Triangle Trigonometry (section 7.2), Algebra and Trigonometry 2e, OpenStax. <https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry>. "The opposite side is the side across from the angle" Fetched 2026-12-15.
