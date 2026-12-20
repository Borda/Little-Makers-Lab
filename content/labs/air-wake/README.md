# 🌬️ Swirling air behind an obstacle

Ages 7–12 with an adult, about 20 minutes. Compare the motion of two identical threads on either side of a can, then repeat at the same rear position with the can removed. The [paper windsock](../paper-windsock/README.md) shows the first direction of a gust. Here the child watches for changes in direction during the gust and checks whether removing the obstacle changes the result.

## 🧪 Family trial

On a clear indoor table away from draughts, set the threads in a straight line through the centre of an unopened 330 ml drink can. For both setups, keep the same card upright and centred on the thread line. Set its starting face 20 cm from the front thread and make one quick 5 cm push towards the can. For each row, watch its thread during the push and return the card after the observation. Wait for the threads to hang still and repeat until you have three observations per row. Record “still”, “one direction” or “changes direction” for each push. Removing the can while leaving both threads in place controls for the greater distance between the fan and the rear thread.

Use intact, unopened cans, blunt pencils and child-appropriate modelling clay. The adult prepares the card and threads. Use two broad, stable clay bases and stop if a stand or the can starts to tip. Clear materials from the table after use.

Air can change direction behind a cylinder. The short threads adapt an airflow visualisation method used to detect changes in local flow direction. A single thread’s flutter can also come from its own motion or from the hand stroke, so it cannot identify individual vortices. Fan strength and thread weight affect repeatability.

Estimated materials cost is CZK 5–30 for the used portion of tape, thread and clay. Reuse card and borrow the pencils, ruler and can. The drink stays sealed during the experiment. No purchases or current prices were recorded.

## 📐 Geometry

The [Blender model](scripts/air_wake.py) reads [centimetres](dimensions.yaml). Running `make model air-wake` confirmed an upright can 6.6 cm across and 11.5 cm high, two 3 cm threads attached at 8 cm and spaced 5 cm from their nearest can edges, and a 15 × 15 cm fan advancing from 20 cm to 15 cm before the first thread in both setups. The pencil bases sit on the table and leave the threads free. The cover enlarges the threads for legibility.

The render depicts the starting position. Thread response, repeatability, physical printing and completion by a child remain to be tested.

## 🔬 Checked science

- Air flowing past a cylinder can change direction in the wake. A pole is another cylinder-shaped obstacle.[^1]
- A lightweight thread can show airflow direction and unsteadiness. A hand-fanned test alone cannot establish that the thread saw a particular vortex.[^2]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Swirling air behind an obstacle* and revise the trial heading.
- **v1.1** — Reset the fan between strokes and let the thread settle before comparing its direction with and without the can.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.0** — Introduce *Swirling air behind an obstacle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Vortex Shedding Simulation: Pressure Isosurface Animation, Boston University. <https://www.bu.edu/tech/support/research/whats-happening/highlights/vortex/>. "There is a complex system of vorticity in the separated flow region behind the cylinder." Fetched 2026-12-20.

[^2]: Notes on Thermodynamics, Fluid Mechanics, and Gas Dynamics, flowvis_03, C. Wassgren, Purdue University. <https://engineering.purdue.edu/~wassgren/teaching/ME30800/NotesAndReading/FlowVisualization_Reading.pdf>. "The tufts show the local direction of the fluid velocity and, hence, are indicators of the local streamline slope." Fetched 2026-12-20.
