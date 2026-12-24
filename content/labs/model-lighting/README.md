# 🏠 Doll’s house lighting

Can you switch off the kitchen without darkening the bedroom? The house on paper shares one drawn battery between two separate paths. [Two bulbs in series](../series-bulbs/README.md) examines a single shared path.

## 🧪 Family trial

On a table, turn an A5 sheet sideways and draw a house with two floors, each 14 cm wide and 4 cm high. Leave 4 cm free below it. Rule two 3 × 3 cm squares side by side on a piece of coloured paper at least 10 × 4 cm, draw one line through the middle of both and cut them out. Lay one square on each floor and draw the paths outwards from its line, so that every gap is exactly as wide as the square.

Set both lines flat in A. Return to A before turning the bedroom switch in C. Start from + each time, trace through the chosen light with a finger and note whether it can reach − without crossing a gap. The paper shows only whether a path is complete.

The last step checks the paper against real lights. The child switches on the lights in two rooms, guesses and switches one off at the wall. Use only the wall switches, with dry hands. Leave sockets, bulbs and wires alone, and never connect the paper house to electricity.

The estimated 30 minutes covers about 20 minutes of drawing and cutting and 10 minutes of tracing and testing. Paper scraps and household tools can bring the cost to CZK 0.

## 📐 Model

The [Blender assembly](scripts/model_lighting.py) uses the [dimensions in centimetres](dimensions.yaml). The cards sit on the sheet with their edges aligned to their 3 cm openings. Turning either switch a quarter turn breaks the horizontal ink path on that branch. The model measured 0.00/0.00 cm of uncovered horizontal path in A, 2.89/0.00 cm in B and 0.00/2.89 cm in C, in kitchen/bedroom order. The rotated ink stripe is 0.11 cm wide and touches neither branch endpoint. A third square fits over the common path beside the battery for the last challenge. Print use and family trials remain pending.

## 🔬 Checked science

- Each light sits in its own branch, so switching one off stops the flow only there and current continues in the other branch.[^1]
- Current divides between the branches and flows through all complete ones at once. The finger follows one branch at a time, and the card says so.[^2]
- Lights and appliances at home are wired in parallel, so switching one usually leaves the others unaffected.[^3] Simplified model: the source notes that real lights can dim for a moment when another load is switched on.
- The rules for the home test (wall switch only, dry hand, no sockets, bulbs or wires) are precautions of this card, not science claims.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *One-way light*. Set the time to 30 minutes instead of 20. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Doll’s house lighting* and revise the trial instructions.
- **v1.1** — Expand the parallel-circuit reason and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for printed circuit lines.
- **v1.0** — Introduce *Doll’s house lighting* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Two Types of Connections, The Physics Classroom. <https://www.physicsclassroom.com/class/circuits/Lesson-4/Two-Types-of-Connections>. "Since each appliance is in its own separate branch, turning that appliance off merely cuts off the flow of charge to that branch." Fetched 2026-12-24.

[^2]: Parallel Circuits, The Physics Classroom. <https://www.physicsclassroom.com/class/circuits/Lesson-4/Parallel-Circuits>. "The current outside the branches is the same as the sum of the current in the individual branches." Fetched 2026-12-24.

[^3]: Parallel circuit, Energy Education, University of Calgary. <https://energyeducation.ca/encyclopedia/Parallel_circuit>. "The electric outlets in a house are all parallel." Fetched 2026-12-24.
