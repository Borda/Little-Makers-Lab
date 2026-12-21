# 🧲 Nail electromagnet

The child winds insulated bell wire round a steel nail. An adult connects it to one AA cell for a few seconds. The child counts how many paper clips the nail lifts with 10 turns and with 20 turns.

## ❓ Question

How many clips will the nail lift with 10 turns, and how many with 20? The child shows a friend that the nail lifts clips only while the adult holds the circuit closed. When the adult disconnects, the clips drop. The friend can then see that the second coil lifts more.

## ⚖️ Fair test

- **One change:** the number of turns, 10 or 20, wound the same way from the same start under the head.
- **Kept the same:** the whole 2 m of wire stays in the circuit for every trial. The unwound part hangs as slack, so the wire length and the current stay the same. The same nail, the same cell, the same clips and the same lift over the empty dish are used each time.
- **Reset:** the adult disconnects, the clips drop into the empty dish, they are counted and poured back. The cell rests for 1 min between trials. This rest is a design estimate and has not been measured.
- **Third row:** 10 turns again shows run-to-run spread and whether the cell is running down.
- **Residual magnetism:** a steel nail can stay slightly magnetic. A clip still hanging after the disconnection is taken off and counted with the others. Note it in the trial record.

## 🛡️ Safety

- Use one alkaline AA cell only. Never use mains power. Never use a rechargeable or lithium cell, because those can drive a larger current through the short coil.
- The coil and the cell warm up, because the bell wire nearly short-circuits the cell. Only the adult closes the circuit, for 5 s at most, and disconnects at once if anything feels warm. Never leave it connected. Take the cell out of the holder after play. The University of Maryland activity below warns against connecting for more than 10 seconds. This lab halves that.
- The adult strips the wire ends.
- Hold the nail with the point down or away from you, and keep it away from faces.
- Keep paper clips away from small children. Keep phones and bank cards away from the electromagnet.

## 🧰 Supplies and budget

The parts are a 10 cm steel nail (not stainless), 2 m of insulated copper bell wire, one alkaline AA cell, a holder for one AA with two leads, 20 steel paper clips (3 cm), 2 dishes and a 5 cm strip of tape. The adult also needs wire strippers or scissors. The estimated cost is about CZK 100 for the wire, holder, cell and clips. These are estimates, not purchases.

## 📐 Model and geometry

`make model nail-electromagnet` passed with the dimensions in `dimensions.yaml`. The coil is modelled as touching turns of 0.11 cm wire on a 0.45 cm shank. It starts 1 cm below the head.

| Turns (count) | Coil length (cm) | Wire in coil (cm) | Bare tip (cm) | Free lead (cm) |
| ------------- | ---------------- | ----------------- | ------------- | -------------- |
| 10            | 1.10             | 17.6              | 7.64          | 152.4          |
| 20            | 2.20             | 35.2              | 6.54          | 134.8          |

- The lead to the holder is 30.0 cm. Lead, 20-turn coil and free lead total 200 cm.
- The holder sits 21.2 cm from the nail. The free lead ends 2.0 cm from the holder's second lead, so the circuit is open in the opening view.
- The nail rests on its head and shank, tilted 1.7°.
- The slack lies in two flat loops: 2.9 cm radius in front and 19.6 cm radius behind the nail.
- 8 clips lie inside the 10 cm dish.

The model does not simulate current, heating or magnetism. Whether 10 turns on one AA lifts any clip, and how many 20 turns lift, needs a physical trial.

## 📚 Sources

- [TeachEngineering](https://www.teachengineering.org/activities/cub-3079-electromagnets-electricity-magnetic-field-activity) tests a wire-wrapped nail with paper clips or staples and advises switching off the electromagnet between tests to prevent overheating. Here the wire length is fixed, so the current stays about the same and each turn adds its own field.
- American Nuclear Society, Oak Ridge/Knoxville Local Section, Science Club (2007). *Electromagnetism.* The kit uses a 4-inch iron nail, insulated copper wire and one AA battery, with about ten wraps to pick up paper clips. [PDF](https://rsicc.ornl.gov/scienceclub/2007/Electromagnetism.pdf). This lab replaces its taped, continuous connection with a short connection held by an adult.

## 🧪 Trial notes

No physical trial yet. To be checked:

- How many clips each coil lifts on one AA.
- How warm the coil and cell get after 5 s.
- Whether 1 min of rest keeps the third row close to the first.
- Whether the coil slides off the nail for the third challenge.
- Whether the head end, nearer the coil, lifts more clips than the point. The card uses the point, 6.5–7.6 cm from the coil, so 10 turns may lift none. Try both ends.

## 🔬 Checked science

- Electric current in a coil of wire makes magnets, so the nail becomes a magnet while the current runs.[^1]
- More turns of the coil make a stronger electromagnet, so 20 turns should lift more than 10.[^2] The source rule is current times turns. The card keeps the wire length fixed, so the current stays about the same and the turns carry the change. A real trial still has to show how many clips each coil lifts.
- Electromagnets lift scrapped cars in a scrapyard.[^3]
- A low-resistance path across a battery makes heat that can melt insulation, so the adult connects for 5 s at most and unplugs if it warms.[^4] The source describes a short circuit in mains wiring. The 5 s limit is a design choice, not a measured value.
- Why a rechargeable or lithium cell is excluded (a larger current through the short coil): unable to verify. No source was opened for this reason, so the card keeps the rule as a precaution and the family may check it.

## 📝 Changelog

- **v3.0** — Expand the coil and circuit build to eight illustrated steps.
- **v2.0** — Add family play and discovery tasks to *Nail electromagnet* and revise the trial instructions.
- **v1.0** — Cite TeachEngineering for testing the electromagnet and avoiding overheating.
- **v1.0** — Introduce *Nail electromagnet* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Ferromagnets and Electromagnets, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/22-2-ferromagnets-and-electromagnets>. "Electromagnetism is the use of electric current to make magnets." Fetched 2026-12-15.

[^2]: 7.3: Electromagnetism, Fundamentals of Instruments and Electricity, Sacramento City College via LibreTexts. <https://workforce.libretexts.org/Courses/Sacramento_City_College/MET_256_-_Fundamentals_of_Instruments_and_Electricity_(Gentry)/07:_Electromagnetism/7.03:_Electromagnetism>. "is proportional to the product (multiplication) of the current through the electromagnet and the number of complete coil “turns” formed by the wire" Fetched 2026-12-15.

[^3]: Ferromagnets and Electromagnets, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/22-2-ferromagnets-and-electromagnets>. "a wrecking yard crane that lifts scrapped cars" Fetched 2026-12-15.

[^4]: Household Wiring and Electrical Safety, University Physics Volume 2, OpenStax (Rice University). <https://openstax.org/books/university-physics-volume-2/pages/10-6-household-wiring-and-electrical-safety>. "thermal energy can quickly raise the temperature of surrounding materials, melting the insulation and perhaps causing a fire" Fetched 2026-12-15.
