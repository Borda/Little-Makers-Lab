# 📐 Triangular braces

Can one strip of tape stop a square from leaning both ways? The [paper bridge](../paper-bridge/README.md) tests bending under a load. Here a child watches the angles at folded corners change while the four walls stay the same length.

## 🧪 Family trial

Work indoors on a smooth table. Use thin, uncreased card cut from a clean box. At 6, 12 and 18 cm, fold the strip across its width in the same direction. Open and close each fold five times, because stiff folds hold the frame before any tape does. Wrap 3 cm of tape around the base of the last corner where the ends meet, half on each wall, and stand the frame with that corner at the front right. The strip needs a flat piece of card at least 24 cm long. Masking tape wider than 1 cm works in the same place.

Draw a 6 × 6 cm square on squared paper and stand the frame on it. The square shows whether the frame is square, gives the starting place for every push and shows the 1 cm that counts as a yes.

1. Hold the front wall in place. Gently slide the back wall to the left, put the frame back on the square and slide it to the right. Record a yes only if the back wall moves 1 cm from its line while the walls stay straight. Stop if a wall buckles or a joint peels.
2. Reset the frame. Stick a 12 cm strip of masking tape over the front left corner and fold its end down. Hold that end, pull the tape tight to the back right corner and press it onto the outside. Repeat both pushes with the same hand and light touch.
3. Reset again and add a matching strip from front right to back left. Repeat the test. Compare the prediction with the single-strip result. The last challenge moves on to the [toothpick cube](#-toothpick-cube).

Two faults have their own pictures. Round corners show stiff folds. Tape that hangs loose on the square frame was not pulled tight, so the back wall moves before the tape can hold it.

## 📐 Geometry

The [model](scripts/triangle_brace.py) uses the [dimensions in centimetres](dimensions.yaml). The 24 × 3 cm strip forms four 6 cm walls. Blender checked the square rim and the ends of each added diagonal. Each spans 8.485 cm, leaving 1.757 cm of tape at each end. The saved scene shows the crossed pair on a 21 × 15 cm sheet of squared paper with 5 mm squares, whose lines meet the 6 cm walls. Folds have ideal sharp edges and the tabs approximate the tape pinched over a corner.

With the front held still, a hypothetical 1 cm shift to the right leaves a depth of √35 cm because each side stays 6 cm long. The front-left to back-right diagonal would need to reach √84 cm (9.165 cm), while the other shortens to √60 cm (7.746 cm). A left shift reverses the lengths. Expect the first strip to resist a right shift and wrinkle during a left shift. The second strip should resist the left shift too.

This is a geometry check. Tape adhesion, crease stiffness, hand pressure and the visibility of the movement still need a physical build and a child trial.

## 🧊 Toothpick cube

The optional [toothpick cube sheet](drawings/craft.svg) takes the same question into three dimensions for older children. Twelve toothpicks join eight balls of modelling clay into a cube, and 10 cm skewer pieces brace its faces. The card keeps its tape route unchanged. Its last challenge asks which walls of the cube need a brace, and the card footer links to the sheet.

- Picture 1 shows two plain squares and a full-size pattern for each. Four 2 cm clay balls sit 7.5 cm apart between centres. The sides use 65 mm toothpicks. The ring on the small cube shows where the bottom square goes. Below the pattern, the adult symbol and scissors mark a separate full-size gauge for cutting four 10 cm skewer pieces. Keep fingers clear of the points.
- Compare the same square without a brace (1) and with one diagonal (2). Hold the near side and give the far side the same gentle push left and right, squaring up before each push. Use the 1 cm bar in picture 1 to judge movement here and in pictures 4 to 6. The two row icons match the two builds. Record yes or no for each direction.
- Picture 3 shows the diagonal removed. Stand one toothpick in each bottom ball and lower the other plain square onto all four uprights. Compare the bare cube (4), front and back braces (5) and all four wall braces (6). The faded back distinguishes the two faces. Hold the base, push the top right and then away, resetting before each push. Each arrow asks whether the top moved as far as the 1 cm bar in picture 1. Record yes or no beside it.
- Each wall brace runs from the lower left to the upper right corner of its wall seen from outside, so every ball holds three toothpicks and one brace.
- The clay corners turn freely, which shows which faces keep their shape. A stiff brace can push as well as pull, unlike the tape on the card. Hot glue is left out by design: glued corners could stiffen the bare frame and hide the lean.
- An adult cuts each skewer piece. The toothpick points and the cut skewer ends go into the clay. The adult box asks for the skewers to be cut and the toothpicks kept from toddlers.

Model results from `make model triangle-brace`. The script builds the braced cube beside the card frame and hides it from renders, so the opening image is unchanged.

- With 6.5 cm toothpicks pushed 0.5 cm into 2 cm balls, the ball centres sit 7.5 cm apart and the cube measures 9.5 cm outside. A 10 cm brace then reaches 0.697 cm into each ball. The narrowest gap between two sticks inside one ball is 0.104 cm. At the same depth, a 10 cm brace fits toothpicks from 6.1 to 6.9 cm long.
- If the top moves 1 cm to the right while the uprights keep their length, the front brace would need 11.292 cm and the back brace 9.874 cm. The two side braces keep 10.607 cm. A shift away from the child swaps the walls.
- With the corners treated as free hinges and the bottom balls held, the bare cube has 4 independent ways to move and leans both ways. With front and back braces it has 2, stays put to the right and still leans away. With all four walls braced it has none. A square held on one side leans until one stiff brace crosses it.

This is a geometry check. Toothpick length, clay stiffness, how deep a child pushes each stick and whether a stick slides into soft clay under a push still need a physical build and a child trial. The test asks for a gentle push for that reason. Clay-ball models show whether a shape can change, not how much load it can carry.[^7] Estimated material cost is CZK 50–100 for a pack of toothpicks, skewers and modelling clay. No prices have been checked. The full-size picture uses the values in `dimensions.yaml` and must be redrawn if they change.

## 📚 Sources

- [TeachEngineering, History and Testing Shapes of Strength for Buildings](https://www.teachengineering.org/activities/cub_intro_lesson01_activity1) demonstrates a hinged square split into triangles. Folded card replaces the pinned strips.
- [Structures, Unit 1 and Technology Study File 7](https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf#page=6) explains how reversing the push changes a diagonal from tension to compression and why opposing ties help. The flexible tape here works as a tie.
- Use rounded-end scissors. An adult supervises cutting in this activity.
- The Royal Institution spaghetti towers sheet suggests starting with a simple cube of spaghetti and marshmallows.[^6] The toothpick cube uses toothpicks, skewers and modelling clay instead.

## 🔬 Checked science

- A shape with four or more straight sides can be bent out of shape by changing its corner angles, but a triangle cannot change shape because its third side holds the other two in place.[^1]
- A square or rectangle frame tends to collapse sideways when its corner joints can move, and a diagonal member across it turns the frame into two triangles.[^2]
- A diagonal acts as a tie (pulled) for a push in one direction and as a strut (squeezed) for a push in the other direction. This is a simplified model for the card: the paper tape can only pull, so on the squeezed side it wrinkles instead of pushing back, which is the card's own reading of the source.[^3]
- Scaffold frames are braced with diagonal braces.[^4]
- Some shelving units also use cross bracing to prevent sideways collapse.[^5] The card uses scaffolding as the example.
- A simple cube of spaghetti and marshmallows collapses with a little push on one corner because its corners act as hinges.[^8] The toothpick cube shows the same lean.
- Three-dimensional girders made by joining flat girders need diagonal joining members when they must resist shear.[^9] The toothpick cube braces its walls for the same reason.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Truss tower*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Triangular braces* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toothpick cube*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- Drop cutting and craft supervision links and keep the practical notes.
- Source cross-bracing in shelving.
- **v1.1** — Replace inaccessible sources for *Triangular braces* and update the supporting notes.
- **v1.1** — Add checked-science sources and a scaffolding example behind the diagonal brace explanation.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Triangular braces* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^7]: Structures Post 16, Unit 5, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf#page=70>. "small balls of either Plasticine or Bluetack for connectors. This can assist visualisation but gives no indication of structural integrity." Fetched 2026-12-19.

[^6]: Spaghetti towers, Royal Institution. <https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf>. "You could start by building a simple cube and seeing what you need to do to make a taller structure that remains standing." Fetched 2026-12-19.

[^1]: Spaghetti towers, Royal Institution. <https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf>. "Triangles cannot change shape like this because the corners are not like hinges; the third side holds the other two in place." Fetched 2026-12-15.

[^2]: Structures Post 16, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf>. "Both squares and rectangles have a tendency to collapse sideways when compressed, particularly if the corner joints are free to move." Fetched 2026-12-15.

[^3]: Structures Post 16, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf>. "By placing just one member in the position shown it is possible for it to act as a strut or a tie depending upon the direction of collapse." Fetched 2026-12-15.

[^4]: 29 CFR 1926.452(c)(2), Occupational Safety and Health Administration, reproduced by Cornell Legal Information Institute. <https://www.law.cornell.edu/cfr/text/29/1926.452>. "Frames and panels shall be braced by cross, horizontal, or diagonal braces" Fetched 2026-12-15.

[^5]: Non-Structural Earthquake Seismic Bracing Safety Program, Heavy-Duty Shelving or Industrial Storage Rack, pp. 18–19, UC Berkeley Environment, Health & Safety. <https://ehs.berkeley.edu/sites/default/files/publications/non-structural_earthquake_seismic_bracing_safety_program.pdf#page=18>. "heavy duty shelving that has cross bracing or solid sides and backing that will prevent longitudinal collapse." Fetched 2026-12-16.

[^8]: Spaghetti towers, Royal Institution. <https://www.rigb.org/sites/default/files/attachments/spaghettitowers_infosheet_0_1.pdf>. "it only needs a little push on one corner to make it collapse. That’s because the corners of the cube act as hinges." Fetched 2026-12-19.

[^9]: Structures Post 16, Technology Study File 7, The Engineering Council (Technology Enhancement Programme). <https://assets.ctfassets.net/pc40tpn1u6ef/file-24076/476c98b646e962301a643b89ecdf00b2/21141-16Structures.pdf#page=117>. "care has to be taken to include diagonal joining elements if shear forces must be resisted. Structures of this type are often seen as bridges." Fetched 2026-12-19.
