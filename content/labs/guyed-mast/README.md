# 🏗️ Guyed straw mast

Which way does a mast lean when a guy line goes slack? [Triangular braces](../triangle-brace/README.md) holds a square frame by joining corners. This card compares the pull left at the top of a single mast after one anchor is loosened. The [guyed tent](../tent-bracing/README.md) follows.

## 🧪 Family trial

Use a dry, level indoor table. Cut a 20 × 20 cm square of card and mark its centre. An adult cuts stiff card in advance. Place A 8 cm behind the centre. Draw a line 4 cm in front of the centre. Mark B and C on that line 7 cm to each side of the centre line. Draw a pencil line from the centre through each anchor to the edge.

Knot each 16 cm string twice to a fabric hair tie and mark it 10 cm from the knot. Lay the straw on the table and tack the three lines on one by one, with their marks 1 cm below its top. Then wrap tape round all three. Press a piece of clay as big as a hazelnut onto the centre, make a shallow dimple and widen it by circling the straw. The straw should tilt easily.

Put tape on every tie first. Hold the straw with one hand and tape the ties to the anchors with the other. Each tie should stretch from 3 cm to 35–40 mm. Hair ties and knots differ, so tune the pull by moving a tie along its pencil line. Move it away from the straw when its line sags. Move it closer when the straw leans towards it.

1. Predict a direction for each anchor. An adult grips the chosen tie, lifts only its tape and slowly moves it towards the straw. The child keeps their face back, leaves the free-standing straw alone and watches its top from a distance.
2. Draw an arrow in the table for the direction the straw leans or falls. If it stays upright, record a dot and widen the dimple. Stop and reset if another anchor peels or the clay shifts.
3. Return the loose tie to its mark and start with the mast upright before releasing each of the other anchors. Double-check the strongest lean by repeating that release.

A child from 7 can measure, knot, tape and test alone. An adult only cuts stiff card and loosens the anchors. A younger helper can hold the straw. Age 7–12 and 25 minutes are estimates. Allow under CZK 50 for string, tape, one straw and small portions of reused card and clay. Use three matched fabric hair ties already at home. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/guyed_mast.py) reads [centimetres](dimensions.yaml). The 12 cm straw sits in a 0.22 cm deep dimple with about 0.13 cm radial clearance. The three 13.69–13.72 cm taut paths each include 10 cm of string and 3.69–3.72 cm of elastic, so a 3 cm tie stretches by about 7 mm. The remaining 6 cm of each 16 cm string is for the knot and the tape. Any end above the tape is cut off. The horizontal resultant of the two remaining equal pulls points away from the released anchor in all three cases.

The geometry leaves the mast able to begin tilting. The amount of tilt, feel of the ties, adhesion and visibility in use need a physical build and a child trial. Print proof is pending.

## 📚 Sources

- [OpenStax College Physics 2e, §4.5](https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces) explains the direction of the pull along a taut cable. The miniature has a clay pivot and low-tension fabric links to show the direction of their combined pull.
- Use rounded scissor tips. An adult handles anchor release so a line can go slack gradually.

## 🔬 Checked science

- Each taut line pulls the top of the straw towards its anchor.[^1] When one line goes slack, the horizontal pulls of the other two no longer balance. The geometry check above gives their combined direction for this model.
- Guy wires can support tall communication towers.[^2] The model uses three lines at one height to make their combined pull visible.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *A tent with a guy line*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Guyed straw mast* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Update the references for cable tension and guyed towers.

- **v1.1** — Add checked-science sources and reword the reason about loosening one guy rope.

- **v1.0** — Introduce *Guyed straw mast* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Normal, Tension, and Other Examples of Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "Any flexible connector, such as a string, rope, chain, wire, or cable, can exert pulls only parallel to its length" Fetched 2026-12-15.

[^2]: Telecommunications Facilities, Connecticut Siting Council. <https://portal.ct.gov/-/media/CSC/CSCtower307pdf.pdf>. "GUYED lattice towers are supported by guy wires" Fetched 2026-12-15.
