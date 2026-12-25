# 🪢 Coupled pendulums

## 🧪 Family trial

Release just one of two equal-length sock pendulums attached to a flexible shared cord. Pull A forward, perpendicular to the shared cord, so the pair swings in parallel planes and never touches. Start B at rest. In three otherwise identical trials, observe when B first travels further from its rest position than A. Stop each observation after 30 seconds if B has yet to overtake A. Bring both bobs to rest before repeating. The initial deflection, chair spacing, cord sag, masses and lengths stay fixed. For the older challenge, tie only B at a new mark 15 cm from the centre of its sock. This investigates exchange of swing energy over time, where Pendulum clock measures the period of one pendulum. [Texas A&M’s multiple pendulum demonstration](https://plc.tamu.edu/demo/multiple-coupled-pendulum/) shows how motion passes through a shared support to pendulums of the same length.

The child ties each string around a sock on the table and marks 20 cm from the sock centre. Tying the mark to the cord then sets the length without adjusting a hanging knot. The adult ties the cord between the chairs, sets its sag and secures the chairs.

## 🏠 Supplies and site

Use an indoor space with a clear swing area and two stable chairs with open backs that can hold the cord at the same height. Each string is 50 cm long because about 16 cm goes around the sock. An adult ties the cord between the chair backs away from walkways, sets the sag and secures the chairs. Stop if the chairs or knots shift. Untie the setup after the test. Estimated expendables cost CZK 5–20 for string. Reuse the chairs, socks, ruler, pen and timer.

## 📐 Model

The [scene](scripts/coupled_pendulums.py) measures 20 cm from the cord to each sock centre, 15 cm between swing planes and a cord sag of 2 cm. The 5 cm release, the 15 cm shorter variant and the 10 cm clearance between bobs fit in the static model. A 50 cm string leaves about 17 cm for both knots.

The sag matters. Treating the cord as weightless and the swings as small, a calculation puts the moment when B overtakes A near 7 s for a 2 cm sag and near 13 s for 1 cm. A nearly straight cord passes too little motion within 30 s. About 2 mm of chair movement separates a taut cord from a 2 cm sag, and 1 cm brings it to nearly 5 cm, so the chairs must stay fixed between runs. These are estimates, not measurements. Transfer times, physical assembly, print and child use await trials.

## 🔬 Checked science

- The swinging pendulum tugs on the shared support.[^1] The demonstration uses a bar. Here the connecting cord carries the tug to pendulum B.
- When the pendulums are equally long, the tugs arrive at B’s natural swinging rate, so B starts to swing as well.[^2] The child tests how soon B swings further than A with the two socks 15 cm apart.
- Pushes at the right moments make a playground swing go higher.[^4] The card uses this as the everyday case of the same cause.
- For small swings, a longer pendulum takes more time per swing.[^3] Shortening B by 5 cm changes its natural rate. The effect on the transfer is for the child to test.

## 📝 Changelog

- **v3.1** — Clarify step 4 and building step 4. Redraw the opening picture, the test pictures, the walkthrough and building picture 4.
- **v3.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v3.0** — Add a simpler start and a link to *Uphill track*. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Coupled pendulums* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Coupled pendulums* and update the supporting notes.
- **v1.1** — Add checked-science sources and explain why pendulum B starts swinging, with adult-only knot steps.
- **v1.0** — Introduce *Coupled pendulums* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Multiple Coupled Pendulum, Texas A&M University Physics Lab Center. <https://plc.tamu.edu/demo/multiple-coupled-pendulum/>. "it pulls slightly on the connecting bar on top." Fetched 2026-12-15.

[^2]: Multiple Coupled Pendulum, Texas A&M University Physics Lab Center. <https://plc.tamu.edu/demo/multiple-coupled-pendulum/>. "the other (same length) pendula will start to swing" Fetched 2026-12-15.

[^4]: College Physics 2e, §16.8 Forced Oscillations and Resonance, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-8-forced-oscillations-and-resonance>. "A child on a swing is driven by a parent at the swing’s natural frequency to achieve maximum amplitude." Fetched 2026-12-24.

[^3]: University Physics Volume 1, §15.4 Pendulums, equation 15.19, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-4-pendulums>. "The period of a simple pendulum depends on its length and the acceleration due to gravity." Fetched 2026-12-15.
