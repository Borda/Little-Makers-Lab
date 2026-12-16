# 📐 Triangular braces

Can one strip of tape stop a square from leaning both ways? The [paper bridge](../paper-bridge/README.md) tests bending under a load. Here a child watches the angles at folded corners change while the four walls stay the same length.

## 🧪 Family trial

Work indoors on a smooth table. Use thin, uncreased card cut from a clean box. At 6, 12 and 18 cm, fold the strip across its width in the same direction. Wrap 3 cm of tape around the base of the last corner where the ends meet. Stand the square with that seam at the back left. If the corners stick, work the folds gently before testing.

1. Hold the front wall in place. Start square for every push. Try to slide the back wall gently to the left, then to the right. Record a yes only if the corners visibly change angle while the walls stay straight. Stop if a wall buckles or a joint peels.
2. Reset the square. Lay a 12 cm strip of masking tape sticky side down over the open top from front left to back right. Pinch the ends down around the outside corners, leaving no slack. Repeat both pushes with the same hand and light touch.
3. Square up again and add a matching strip from front right to back left. Repeat the test. Compare the first prediction with the single-strip result. For the last challenge, leave only the second strip in place.

Age 7–12 and 20 minutes are estimates. Allow under CZK 50 for the tape used with reclaimed card. Assume a borrowed ruler, pencil and round-tipped scissors. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/triangle_brace.py) uses the [dimensions in centimetres](dimensions.yaml). The 24 × 3 cm strip forms four 6 cm walls. Blender checked the square rim and the ends of each added diagonal. Each spans 8.485 cm, leaving 1.757 cm of tape at each end. The saved scene shows the crossed pair. Folds have ideal sharp edges and the tabs approximate the tape pinched over a corner.

With the front held still, a hypothetical 1 cm shift to the right leaves a depth of √35 cm because each side stays 6 cm long. The front-left to back-right diagonal would need to reach √84 cm (9.165 cm), while the other shortens to √60 cm (7.746 cm). A left shift reverses the lengths. Expect the first strip to resist a right shift and wrinkle during a left shift. The second strip should resist the left shift too.

This is a geometry check. Tape adhesion, crease stiffness, hand pressure and the visibility of the movement still need a physical build and a child trial.

## 📚 Sources

- [TeachEngineering, History and Testing Shapes of Strength for Buildings](https://www.teachengineering.org/activities/cub_intro_lesson01_activity1) demonstrates a hinged square split into triangles. Folded card replaces the pinned strips.
- [Structures, Unit 1 and Technology Study File 7](https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf#page=6) explains how reversing the push changes a diagonal from tension to compression and why opposing ties help. The flexible tape here works as a tie.
- [Nottinghamshire County Council, Perlethorpe Safety Codes of Practice](https://www.nottinghamshire.gov.uk/media/1494905/perlethorpe-codes-of-practice.pdf#page=28) specifies rounded scissor ends. An adult supervises cutting in this activity.

## 🔬 Checked science

- A shape with four or more straight sides can be bent out of shape by changing its corner angles, but a triangle cannot change shape because its third side holds the other two in place.[^1]
- A square or rectangle frame tends to collapse sideways when its corner joints can move, and a diagonal member across it turns the frame into two triangles.[^2]
- A diagonal acts as a tie (pulled) for a push in one direction and as a strut (squeezed) for a push in the other direction. This is a simplified model for the card: the paper tape can only pull, so on the squeezed side it wrinkles instead of pushing back, which is the card's own reading of the source.[^3]
- Scaffold frames are braced with diagonal braces.[^4]
- Some shelving units also use cross bracing to prevent sideways collapse.[^5] The card uses scaffolding as the example.

## 📝 Changelog

- Source cross-bracing in shelving.
- **v1.1** — Replace inaccessible sources for *Triangular braces* and update the supporting notes.
- **v1.1** — Add checked-science sources and a scaffolding example behind the diagonal brace explanation.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Triangular braces* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Spaghetti towers, Royal Institution. <https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf>. "Triangles cannot change shape like this because the corners are not like hinges; the third side holds the other two in place." Fetched 2026-12-15.

[^2]: Structures Post 16, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf>. "Both squares and rectangles have a tendency to collapse sideways when compressed, particularly if the corner joints are free to move." Fetched 2026-12-15.

[^3]: Structures Post 16, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf>. "By placing just one member in the position shown it is possible for it to act as a strut or a tie depending upon the direction of collapse." Fetched 2026-12-15.

[^4]: 29 CFR 1926.452(c)(2), Occupational Safety and Health Administration, reproduced by Cornell Legal Information Institute. <https://www.law.cornell.edu/cfr/text/29/1926.452>. "Frames and panels shall be braced by cross, horizontal, or diagonal braces" Fetched 2026-12-15.

[^5]: Non-Structural Earthquake Seismic Bracing Safety Program, Heavy-Duty Shelving or Industrial Storage Rack, pp. 18–19, UC Berkeley Environment, Health & Safety. <https://ehs.berkeley.edu/sites/default/files/publications/non-structural_earthquake_seismic_bracing_safety_program.pdf#page=18>. "heavy duty shelving that has cross bracing or solid sides and backing that will prevent longitudinal collapse." Fetched 2026-12-16.
