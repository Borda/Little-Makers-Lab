# 🏠 Doll’s house lighting

Can you switch off the kitchen without darkening the bedroom? A house front of thick card shares one drawn battery between two separate paths. Two card switches turn on split pins. [Two bulbs in series](../series-bulbs/README.md) examines a single shared path.

## 🧪 Family trial

Turn an A5 sheet sideways and rule three lines right across it, 4, 8 and 12 cm from the bottom edge. They make a cellar, a bedroom and a kitchen. Cut off both top corners from the ends of the top line to a point 4 cm along the top edge, so the whole sheet becomes the house. Rule two 3 × 3 cm squares side by side on thin card, draw one line through the middle of both, put a dot on it in the middle of each square and cut them out.

Put a dot on both floors, 10 cm from the left edge and 2 cm above the floor line, then glue the whole sheet to thick card. An adult cuts the card out along the paper and pierces the four dots with an awl. A split pin holds each square. Its legs are spread at the back and taped flat, which takes about 5 of 65 minutes of adult work with a child of 7. The lamps, the battery and the paths are drawn last, outwards from the line on each square, so that every gap is exactly as wide as the square.

Set both lines flat in A. Return to A before turning the bedroom switch in C. Start from + each time, trace through the chosen light with a finger and note whether it can reach − without crossing a gap. The house shows only whether a path is complete.

The last step checks the model against real lights. The child switches on the lights in two rooms, guesses and switches one off at the wall. Use only the wall switches, with dry hands. Leave sockets, bulbs and wires alone, and never connect the house to electricity. No battery, wire or foil belongs to this build, so the metal pins carry no current and cannot bridge anything. The pins are small and can scratch, so they stay away from small children.

The estimated 35–65 minutes cover building, both kinds of test and putting away. The low end is a quick child of 12, the high end a slow child of 7. Card scraps and household tools can bring the cost down to a few split pins. Without them, the simpler start keeps the house as paper with loose squares.

## 📐 Model

The [Blender assembly](scripts/model_lighting.py) uses the [dimensions in centimetres](dimensions.yaml). The house measures 21.0 × 14.8 cm and is 0.33 cm thick. The switches turn about pins 10.0 cm from the left edge and rest with their edges aligned to their 3 cm openings. Turning either switch a quarter turn breaks the horizontal ink path on that branch. The model measured 0.00/0.00 cm of uncovered horizontal path in A, 2.89/0.00 cm in B and 0.00/2.89 cm in C, in kitchen/bedroom order. The rotated ink stripe is 0.11 cm wide and touches neither branch endpoint. The spread legs reach 2.2 cm across, so head and legs stay inside the 3 cm switch and clear of the path ends. A third square fits over the common path beside the battery for the last challenge. The grip of the pins, print use and family trials remain pending.

## 🔬 Checked science

- Each light sits in its own branch, so switching one off stops the flow only there and current continues in the other branch.[^1]
- Current divides between the branches and flows through all complete ones at once. The finger follows one branch at a time, and the card says so.[^2]
- Lights and appliances at home are wired in parallel, so switching one usually leaves the others unaffected.[^3] Simplified model: the source notes that real lights can dim for a moment when another load is switched on.
- The rules for the home test (wall switch only, dry hand, no sockets, bulbs or wires) are precautions of this card, not science claims.

## 📝 Changelog

- **v4.0** — Rebuild *Doll’s house lighting* as a sturdy house front. Cut the roof from the whole A5 sheet, glue it to thick card and turn two card switches on split pins. Put the battery in the cellar and the paths inside the walls. Keep the loose squares as the simpler start. Redraw the pictures, add two building steps and two troubleshooting tips and set the time to 40–65 minutes.
- **v3.0** — Add a simpler start and a link to *One-way light*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Doll’s house lighting* and revise the trial instructions.
- **v1.1** — Expand the parallel-circuit reason and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Doll’s house lighting* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Two Types of Connections, The Physics Classroom. <https://www.physicsclassroom.com/class/circuits/Lesson-4/Two-Types-of-Connections>. "Since each appliance is in its own separate branch, turning that appliance off merely cuts off the flow of charge to that branch." Fetched 2026-12-24.

[^2]: Parallel Circuits, The Physics Classroom. <https://www.physicsclassroom.com/class/circuits/Lesson-4/Parallel-Circuits>. "The current outside the branches is the same as the sum of the current in the individual branches." Fetched 2026-12-24.

[^3]: Parallel circuit, Energy Education, University of Calgary. <https://energyeducation.ca/encyclopedia/Parallel_circuit>. "The electric outlets in a house are all parallel." Fetched 2026-12-24.
