# 🪢 Coupled pendulums

## 🧪 Family trial

Release just one of two equal-length sock pendulums attached to a flexible shared cord. Pull A forward, perpendicular to the shared cord, so the pairs swing in parallel planes and never touch. Start B at rest. In three otherwise identical trials, observe when B first travels further from its rest position than A. Stop each observation after 30 seconds if B has yet to overtake A. Bring both bobs to rest before repeating. The initial deflection, chair spacing, cord tension, masses and lengths stay fixed. For the older challenge, change only B's length. This investigates exchange of swing energy over time, where Pendulum clock measures the period of one pendulum. [Texas A&M’s multiple pendulum demonstration](https://plc.tamu.edu/demo/multiple-coupled-pendulum/) shows how motion passes through a shared support to pendulums of the same length.

## 🏠 Supplies and site

Use an indoor space with a clear swing area and two stable chairs with open backs that can hold the cord at the same height. An adult secures the chairs and the reasonably tight cord away from walkways. Stop if the chairs or knots shift. Untie the setup after the test. Estimated expendables cost CZK 5–20 for string. Reuse the chairs, socks, ruler and timer.

## 📐 Model

The [scene](scripts/coupled_pendulums.py) measures 20 cm from the cord to each sock centre and 15 cm between swing planes. The 5 cm release, the 15 cm shorter variant and the 10 cm clearance between bobs fit in the static model. The drawings illustrate exchange schematically. Transfer times, required tension, physical assembly, print and child use await trials.

## 🔬 Checked science

- The swinging pendulum tugs on the shared support.[^1] The demonstration uses a bar. Here the connecting cord carries the tug to pendulum B.
- When the pendulums are equally long, the tugs arrive at B’s natural swinging rate, so B starts to swing as well.[^2] The child tests how soon B swings further than A with the two socks 15 cm apart.
- For small swings, a longer pendulum takes more time per swing.[^3] Shortening B by 5 cm changes its natural rate. The effect on the transfer is for the child to test.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Coupled pendulums* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Coupled pendulums* and update the supporting notes.
- **v1.1** — Add checked-science sources and explain why pendulum B starts swinging, with adult-only knot steps.
- **v1.0** — Introduce *Coupled pendulums* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Multiple Coupled Pendulum, Texas A&M University Physics Lab Center. <https://plc.tamu.edu/demo/multiple-coupled-pendulum/>. "it pulls slightly on the connecting bar on top." Fetched 2026-12-15.

[^2]: Multiple Coupled Pendulum, Texas A&M University Physics Lab Center. <https://plc.tamu.edu/demo/multiple-coupled-pendulum/>. "the other (same length) pendula will start to swing" Fetched 2026-12-15.

[^3]: University Physics Volume 1, §15.4 Pendulums, equation 15.19, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-4-pendulums>. "The period of a simple pendulum depends on its length and the acceleration due to gravity." Fetched 2026-12-15.
