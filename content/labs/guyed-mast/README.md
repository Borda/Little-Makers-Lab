# 🏗️ Guyed straw mast

Which way does a mast lean when a guy line goes slack? [Triangular braces](../triangle-brace/README.md) holds a square frame by joining corners. This card compares the pull left at the top of a single mast after one anchor is loosened. The [guyed tent](../tent-bracing/README.md) follows.

## 🧪 Family trial

Use a dry, level indoor table. Cut a 20 × 20 cm square of card and mark its centre. An adult cuts stiff card, its hooks too. Place A 8 cm behind the centre. Draw a line 4 cm in front of the centre. Mark B and C on that line 7 cm to each side of the centre line. Draw a pencil line from the centre through each anchor to the edge.

On both sides of each line draw another line 5 mm away and cut along it from the edge to the anchor. Each pair of cuts leaves a hook 1 cm wide. Bend the hooks up a little, by 15 degrees or so, and trim all three to 15 mm from the anchor. Short, equal hooks let every tie slip off in the same way. Like a tent peg, a hook points away from the mast, so the pull draws the tie towards the closed end of the cuts.

Knot each 16 cm string twice to a fabric hair tie and mark it 10 cm from the knot. Lay the 14 cm straw on the table and tack the three lines on one by one, with their marks 35 mm below its top. Then wrap tape round all three. Fold a paper strip 8 × 2 cm round the top as a flag. Press a piece of clay as big as a hazelnut onto the centre, make a shallow dimple and widen it by circling the straw. The straw should tilt easily.

Hold the straw with one hand and slip the ties over the hooks with the other, right to the end of the cuts. Hair ties and knots differ, so tune the pull at the hooks. When a line sags, tape over the last 5 mm of its two cuts. When the straw leans towards a line, make the two cuts there 5 mm longer. The tuned model can stay built, because the ties slip on and off without tape.

1. Predict a direction for each anchor. The child holds the straw while an adult pulls the chosen tie off its hook and holds it tight just above the hook. Pulling the tie over the tip tightens the line for a moment, so a free straw could lean the wrong way first. The child then lets go, checks that the straw is still upright and keeps their face back. Only now does the adult slowly move the tie towards the straw.
2. Draw an arrow in the table for the direction the straw leans or falls. If it stays upright, record a dot and widen the dimple. Stop and reset if another tie slips off or the clay shifts.
3. Return the loose tie to its hook and start with the mast upright before releasing each of the other anchors. Double-check the strongest lean by repeating that release.

A child from 7 can measure, cut the hooks, knot, tape and test alone. An adult only cuts stiff card and loosens the anchors. A younger helper can hold the straw. Age 7–12 and 20–45 minutes are estimates. Allow under CZK 50 for string, tape, one straw and small portions of reused card, paper and clay. Use three matched fabric hair ties already at home. No purchases or prices were verified.

## 📐 Geometry

The [Blender model](scripts/guyed_mast.py) reads [centimetres](dimensions.yaml). The 14 cm straw sits in a 0.22 cm deep dimple with about 0.13 cm radial clearance. The three 13.28–13.31 cm taut paths each include 10 cm of string and 3.28–3.31 cm of elastic. The tie also runs round the 1 cm hook, so its loop stretches by 27–28 %. Slipping it over the tip of a 1.5 cm hook stretches it by 47–48 % for a moment. The remaining 6 cm of each 16 cm string is for the knot and the tape. Any end above the tape is cut off. The lines rise at 55 degrees from the card. A hook bent up by 15 degrees keeps the tie on, because the two angles add up to less than 90 degrees. The horizontal resultant of the two remaining equal pulls points away from the released anchor in all three cases. The flag ends 1.5 cm above the marks, so it does not touch a line.

The geometry leaves the mast able to begin tilting. The amount of tilt, feel of the ties, strength of the card hooks and visibility in use need a physical build and a child trial. Print proof is pending.

## 📚 Sources

- [OpenStax College Physics 2e, §4.5](https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces) explains the direction of the pull along a taut cable. The miniature has a clay pivot and low-tension fabric links to show the direction of their combined pull.
- Use rounded scissor tips. An adult handles anchor release so a line can go slack gradually.

## 🔬 Checked science

- Each taut line pulls the top of the straw towards its anchor.[^1] When one line goes slack, the horizontal pulls of the other two no longer balance. The geometry check above gives their combined direction for this model.
- Guy wires can support tall communication towers.[^2] The model uses three lines at one height to make their combined pull visible.

## 📝 Changelog

- **v4.0** — Anchor *Guyed straw mast* on three hooks cut from the card, so the ties slip on and off without tape. Raise the straw to 14 cm and add a paper flag. Redraw the pictures and add a building step. Set the time to 30–60 minutes.

- **v3.0** — Add a simpler start and a link to *A tent with a guy line*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Guyed straw mast* and revise the trial instructions.

- Drop cutting and craft supervision links and keep the practical notes.

- **v1.1** — Update the references for cable tension and guyed towers.

- **v1.1** — Add checked-science sources and reword the reason about loosening one guy rope.

- **v1.0** — Introduce *Guyed straw mast* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Normal, Tension, and Other Examples of Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-5-normal-tension-and-other-examples-of-forces>. "Any flexible connector, such as a string, rope, chain, wire, or cable, can exert pulls only parallel to its length" Fetched 2026-12-15.

[^2]: Telecommunications Facilities, Connecticut Siting Council. <https://portal.ct.gov/-/media/CSC/CSCtower307pdf.pdf>. "GUYED lattice towers are supported by guy wires" Fetched 2026-12-15.
