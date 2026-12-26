# 🧷 Clothes peg switch

What does the bulb do when you squeeze a spring-loaded peg? [A bulb circuit](../bulb-circuit/README.md) compares connections that are added or removed. Here the wiring stays fixed and the peg opens and closes one pair of contacts.

## 🧪 Family trial

1. Set up on a dry indoor table. Cut two foil strips 2 × 6 cm and fold each lengthwise to 1 × 6 cm. Lay the peg on its side. Slide 2 cm of the first strip between the jaws, bend it over the tip of the upper jaw and tape it on the outside with 3 cm of tape. Bend the free end away for the clip. Fix the second strip to the lower jaw in the same way. Keep the foil clear of the metal spring. Predict what happens at rest, while squeezing the handles and after release.
2. With no kit, move the peg and look from above to see whether the two strips touch. With a borrowed kit, the child traces the connections and records whether the bulb lights in each position. Keep the peg, contacts, wiring and lamp the same in all three trials.
3. For the live test, the adult checks the kit instructions and uses one intact 1.5 V alkaline AA, a compatible holder and 1.5 V bulb in its socket, and three insulated clip leads. With the holder empty, connect plus to the upper foil, the lower foil to one lamp terminal, and the remaining lamp terminal to minus. Keep exposed clips apart and check that every path between the poles passes through the lamp. Never bridge the poles or use a wall outlet.
4. The adult inserts the AA as marked. The child briefly squeezes and releases the wooden handles and watches the bulb. Stop if anything heats up or if the foil or a clip slips. The adult removes the cell immediately after testing and before any adjustment. Keep the loose cell away from children.

The 7–9 challenge compares the gap at the jaw tips over three squeezes, with the AA out. The 10–12 challenge moves both strips to the inner faces of the handle ends, so the new switch closes when squeezed. It uses the other two pieces of tape and also runs with the AA out. Whether the handles of a given peg meet depends on the peg.

The estimated 25 minutes includes preparation. Reused foil, a peg and tape can bring the material cost close to zero. Allow roughly CZK 20 for an optional AA when borrowing the kit. This is a planning allowance. No purchase or local price was verified.

## 📐 Model

The [Blender assembly](scripts/peg_switch.py) uses the [representative sizes](dimensions.yaml) in centimetres. The peg lies on its side. The model swings one jaw around the spring, then returns it to its original position. The foil pads overlap by 2.00 × 1.00 cm at rest and after release. Squeezing leaves a smallest gap of 0.344 cm between the pads and 0.76 cm between the jaw tips, while the handles stay apart. Each 6 cm strip keeps a free tail of 1.68 cm for its clip. The 5.00 cm AA meets both holder terminals. The opening shows the peg at rest, an unlit bulb and the AA beside its empty holder, so it does not reveal the result. Contact quality, spring force, electrical performance and child handling require a physical trial.

## 📚 Design source

- The Institution of Engineering and Technology describes a homemade switch with two pieces of foil, each connected to the circuit.[^2] This activity uses the peg as a spring-loaded hinge and compares one reversible movement with an observation-only option.

## 🔬 Checked science

- A lamp lights only when there is a complete path for the current from + to −.[^1]
- An open switch makes a gap that stops the current. The card uses this for the peg and for a wall switch.[^2] The two pictures of the wall switch are simplified. Real switches differ inside.
- Aluminium foil is a metal, and metals let charge move through them with ease.[^3]
- Joining the poles directly can heat a battery, so the card says never to join them and to stop if anything heats up.[^4]

## 📝 Changelog

- **v4.2** — Keep the rod and lever the same length in both positions of the switch.
- **v4.1** — Clarify step 2. Correct the English wording of the adult help.
- **v4.0** — Add a simpler start and a link to *Conductivity tester*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *Clothes peg switch* and revise the trial instructions.
- **v2.0** — Add an unclip-lead test as a new Improve idea and checked-science sources.
- **v1.1** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Clothes peg switch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: How to make a simple electronic switch, Institution of Engineering and Technology. <https://education.theiet.org/primary/teaching-resources/how-to-make-a-simple-electronic-switch>. "Switches make a gap in the circuit to stop electricity flowing when they are open." Fetched 2026-12-24.

[^1]: Electrical Current, University Physics Volume 2, OpenStax (Rice University). <https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current>. "In order for the lamp to light, there must be a complete path for current flow." Fetched 2026-12-15.

[^3]: College Physics 2e, 18.2 Conductors and Insulators, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "Some substances, such as metals and salty water, allow charges to move through them with relative ease." Fetched 2026-12-24.

[^4]: Do's and don'ts, Energizer. <https://oem.energizer.com/english/dos-donts/>. "This can short-circuit the battery, leading to high heat or leakage." Fetched 2026-12-24.
