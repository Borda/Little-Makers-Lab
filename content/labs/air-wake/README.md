# 🌬️ Swirling air behind an obstacle

Ages 7–12, about 20 minutes. An adult cuts out the cardboard fan beforehand and the child does the rest. The child fans past a drink can and draws which way a thread leans in front of it, behind it and in the same rear spot once the can is gone. The [paper windsock](../paper-windsock/README.md) shows the first direction of a gust. Here the question is what an obstacle does to the wind behind it. The trail goes on to the [current behind a rock](../rock-current/README.md), where floating leaves show the same kind of flow in water.

## 🧪 Family trial

Shut the windows. Press two walnut-sized lumps of modelling clay onto the table and push a pencil into each, point down, so only a blunt end sticks up. Stick 1 cm of a 4 cm thread to a piece of tape and leave 3 cm free. Tape each thread to the side of its pencil that faces the child, with the lower edge of the tape 8 cm above the table. The threads can then swing left and right along the row without touching the pencil.

Stand an unopened, undamaged 330 ml drink can between the pencils. Seen from above, thread A, the centre of the can and thread B lie on one line, each thread 5 cm from the side of the can. Two strips of tape mark 20 cm and 10 cm in front of thread A. The child holds the 15 × 15 cm card upright just above the table and moves it quickly from the far mark to the near one and slowly back, five times in a row. The child watches one thread at a time from the side and draws the direction in which it leaned most, a dot for “still” or two arrows for “back and forth”. The threads hang still again before the next row.

The third row repeats the rear position without the can. Thread B stands farther from the fan than thread A, so only this row shows what the can itself changes. Five strokes in a row replace a single push by design, so the child has more time to watch. The slow return stroke is meant to disturb the threads less. Neither choice has been tried yet.

Any similar obstacle works, such as a mug or a small box. A younger helper can do the fanning. Keep the can sealed and stop when a pencil or the can starts to tip.

Fan strength, thread weight and the way each thread hangs affect the result. Start with a thin sewing thread. If thread A does not move at all, fan faster before testing thread B.

Estimated materials cost is CZK 5–30 for the used portion of tape, thread and clay. Reuse card and borrow the pencils, ruler, scissors and can. No purchases or current prices were recorded.

## 📐 Geometry

The [Blender model](scripts/air_wake.py) reads [centimetres](dimensions.yaml). Running `make model air-wake` confirmed an upright can 6.6 cm across and 11.5 cm high, two threads with 3 cm hanging free from 8 cm and spaced 5 cm from their nearest can edges, and a 15 × 15 cm fan advancing from 20 cm to 10 cm before the first thread with and without the can. The clay bases sit on the table and leave the threads free. The cover enlarges the threads for legibility.

The render depicts the starting position. Thread response, repeatability, physical printing and completion by a child remain to be tested.

## 🔬 Checked science

- Air passing a cylinder forms vortices on its downwind side.[^1]
- Right behind a cylinder the air flows back towards it.[^2] Both sources describe a steady stream. A hand fan gives short gusts, so the card says that thread B “may” point to the can.
- A lightweight thread shows the local direction of the air.[^3] It cannot show which vortex moved it, and part of its swing is its own motion.
- The leaves by a house corner are something to watch, without a claim about the result.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Current behind a rock*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Swirling air behind an obstacle* and revise the trial heading.
- **v1.1** — Reset the fan between strokes and let the thread settle before comparing its direction with and without the can.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.0** — Introduce *Swirling air behind an obstacle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Drag of a Sphere, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-of-a-sphere/>. "A stable pair of vortices are formed on the downwind side of the cylinder." Fetched 2026-12-23.

[^2]: Turbulent Wake Flow Behind a Circular Cylinder, senior design project page, FAMU-FSU College of Engineering. <https://web1.eng.famu.fsu.edu/me/senior_design/2001/team06/cylinder.htm>. "Immediately behind the cylinder , a recirculation region exists with a strong reversing flow." Fetched 2026-12-23.

[^3]: Notes on Thermodynamics, Fluid Mechanics, and Gas Dynamics, flowvis_03, C. Wassgren, Purdue University. <https://engineering.purdue.edu/~wassgren/teaching/ME30800/NotesAndReading/FlowVisualization_Reading.pdf>. "The tufts show the local direction of the fluid velocity and, hence, are indicators of the local streamline slope." Fetched 2026-12-20.
