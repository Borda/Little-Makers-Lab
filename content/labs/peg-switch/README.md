# 🧷 Clothes peg switch

Does a spring-loaded peg light the bulb when you squeeze its handles or when you let go? [A bulb circuit](../bulb-circuit/README.md) compares connections that are added or removed. Here the wiring stays fixed and the peg opens and closes one pair of contacts.

## 🧪 Family trial

1. Set up on a dry indoor table. Cut two foil strips 2 × 6 cm, fold each to 2 × 3 cm and tape one to the inside of each wooden jaw. Leave the centre contact areas uncovered, and leave the foil tabs sticking out on opposite sides for the clips. Keep the foil clear of the metal spring. Predict what happens at rest, while squeezing the handles and after release.
2. With no kit, move the peg and look from the side to see whether the two strips touch. With a borrowed kit, the child traces the connections and records whether the bulb lights in each position. Keep the peg, contacts, wiring and lamp the same in all three trials, or keep the same viewing angle for the unpowered observation.
3. For the live test, the adult checks the kit instructions and uses one intact 1.5 V alkaline AA, a compatible holder and 1.5 V bulb in its socket, and three insulated clip leads. With the holder empty, connect plus to one foil tab, the other tab to one lamp terminal, and the remaining lamp terminal to minus. Keep exposed clips apart and check that every path between the poles passes through the lamp. Never bridge the poles or use a wall outlet.
4. The adult inserts the AA as marked and briefly operates the peg by the wooden handles while the child observes. Stop if anything heats up or if the foil or a clip slips. Remove the cell immediately after testing and before any adjustment. Keep the loose cell away from children.

The estimated 25 minutes includes preparation. Reused foil, a peg and tape can bring the material cost close to zero. Allow roughly CZK 20 for an optional AA when borrowing the kit. This is a planning allowance. No purchase or local price was verified.

## 📐 Model

The [Blender assembly](scripts/peg_switch.py) uses the [representative sizes](dimensions.yaml) in centimetres. The model swings one jaw around the spring, then returns it to its original position. The finished meshes overlap by 2.00 × 0.92 cm at rest and after release. Squeezing produces a 0.315 cm gap at the nearest edge while the contacts remain aligned. Each clip tip lands 1.69 cm beyond the jaw edge on its own foil tab. The 5.00 cm AA meets both holder terminals. The image shows the switch at rest. The glow illustrates a predicted result. Contact quality, spring force, electrical performance and child handling require a physical trial.

## 📚 Sources

- [Institution of Engineering and Technology](https://education.theiet.org/primary/teaching-resources/how-to-make-a-simple-electronic-switch) describes foil contacts opening and closing a circuit. This activity uses the peg as a spring-loaded hinge and compares one reversible movement with an observation-only option.
- [PLAN primary science assessment](https://www.milllane.org.uk/wp-content/uploads/2023/01/PLAN-Examples-of-Work-Y4-Electricity-FV.pdf#page=12) shows homemade switches with wooden pegs and two metal contacts.
- [Energizer battery care](https://oem.energizer.com/english/dos-donts/) covers battery condition, correct polarity and the risk of heating from a short circuit.

## 🔬 Checked science

- A lamp lights only when there is a complete path for the current from + to −.[^1]
- A switch controls a circuit by closing or opening that path, as in a light switch.[^2]
- Joining the poles directly makes heat, so the card says never to join them and to stop if anything heats up.[^3] The source describes a short circuit in mains wiring.
- Aluminium foil carries the current: unable to verify. The card relies on it but states it only through the path “+ through foil and bulb to −”. No source was opened for it.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Clothes peg switch* and revise the trial instructions.
- **v2.0** — Add an unclip-lead test as a new Improve idea and checked-science sources.
- **v1.1** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Clothes peg switch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Electrical Current, University Physics Volume 2, OpenStax (Rice University). <https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current>. "In order for the lamp to light, there must be a complete path for current flow." Fetched 2026-12-15.

[^2]: Electrical Current, University Physics Volume 2, OpenStax (Rice University). <https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current>. "The switch is there to control the circuit." Fetched 2026-12-15.

[^3]: Household Wiring and Electrical Safety, University Physics Volume 2, OpenStax (Rice University). <https://openstax.org/books/university-physics-volume-2/pages/10-6-household-wiring-and-electrical-safety>. "thermal energy can quickly raise the temperature of surrounding materials, melting the insulation and perhaps causing a fire" Fetched 2026-12-15.
