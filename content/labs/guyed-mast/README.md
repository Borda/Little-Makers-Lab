# 🏗️ Guyed straw mast

Which way does a mast lean when a guy line goes slack? [Triangular braces](../triangle-brace/README.md) holds a square frame by joining corners. This card compares the pull left at the top of a single mast after one anchor is released.

## 🧪 Family trial

Use a dry, level indoor table. Cut a 20 × 20 cm square of card and mark its centre. Place A 8 cm behind the centre. Draw a line 4 cm in front of the centre. Mark B and C on that line 7 cm left and right of the centre line. Help with cutting. Press a shallow dimple into a flattened piece of clay and rest the straw in it. The straw should be able to pivot.

Tie each string to one fabric hair tie. Hold the straw upright while taping the free string ends 1 cm below its top. Use similar knots and tape tabs. Let the strings take up most of each line's length so the ties stretch only a few millimetres. Hold the straw until the three anchors are secure. If it leans too far before the test, retape the links with similar tension.

1. Predict a direction for each anchor. Ask an adult to grip the chosen tie, lift only its tape and gently let its tension out while the child observes from above.
2. Draw an arrow on the table card for the direction the straw leans. If it stays upright, record a dot. Stop and reset if another anchor peels or the clay shifts.
3. Return the loose tie to its mark and start with the mast upright before releasing each of the other anchors. Double-check the strongest lean by repeating that release.

Age 7–12 and 25 minutes are estimates. Allow under CZK 50 for string, tape, one straw and small portions of reused card and clay. Use three matched fabric hair ties already at home. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/guyed_mast.py) reads [centimetres](dimensions.yaml). The 12 cm straw sits in a 0.22 cm deep dimple with about 0.13 cm radial clearance. The three 13.69–13.72 cm taut paths each include 3.30 cm of elastic and 10.39–10.42 cm of exposed string. Sixteen centimetres of string per line leaves room for attaching both ends. The horizontal resultant of the two remaining equal pulls points away from the released anchor in all three cases.

The geometry leaves the mast able to begin tilting. The amount of tilt, feel of the ties, adhesion and visibility in use need a physical build and a child trial. Print proof is pending.

## 📚 Sources

- [OpenStax College Physics 2e, §4.5](https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces) explains the direction of the pull along a taut cable. The miniature has a clay pivot and low-tension fabric links to show the direction of their combined pull.
- Use rounded scissor tips. An adult handles anchor release so a line can go slack gradually.

## 🔬 Checked science

- Each taut line pulls the top of the straw towards its anchor.[^1] When one line goes slack, the horizontal pulls of the other two no longer balance. The geometry check above gives their combined direction for this model.
- Guy wires can support tall communication towers.[^2] The model uses three lines at one height to make their combined pull visible.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Guyed straw mast* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Update the references for cable tension and guyed towers.

- **v1.1** — Add checked-science sources and reword the reason about loosening one guy rope.

- **v1.0** — Introduce *Guyed straw mast* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Normal, Tension, and Other Examples of Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "Any flexible connector, such as a string, rope, chain, wire, or cable, can exert pulls only parallel to its length" Fetched 2026-12-15.

[^2]: Telecommunications Facilities, Connecticut Siting Council. <https://portal.ct.gov/-/media/CSC/CSCtower307pdf.pdf>. "GUYED lattice towers are supported by guy wires" Fetched 2026-12-15.
