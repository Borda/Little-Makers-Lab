# ❓ Electric quiz

Build a matching game on a box lid with hidden links rather than a fixed quiz topic. The pictures use shapes on the question side and their numbers of corners, in mixed order, on the answer side. Question 1 always belongs to answer B, 2 to C and 3 to A. The template also holds two strips for a second theme, so the wiring can stay when the riddles change. A friend guesses, then the child touches the riddle and each answer with two insulated probes and records the guess and the letter at which the bulb lights.

## 🧪 Family trial

Use a dry indoor table. The rim of the lid hides the leads and keeps their clips off the table. The child cuts and tapes the template, draws the riddles, pushes in the pins, spreads their legs, marks the back and clips on the three links while no battery is in the circuit.

An adult pierces the six holes and builds the tester: one lead joins the empty holder to the lamp and one lead hangs from each free contact as a probe. The kit needs six insulated leads in all, three behind the lid and three in the tester. Keep the 1.5 V incandescent bulb in the circuit at all times. Follow the kit manual and use its rated fused one-AA holder. Only the adult inserts and removes the one intact 1.5 V AA. It goes in when the lid lies face up and the probes lie apart, stays in for the round of three riddles and comes out after it. The adult stays by the game.

The child runs the test. With dry hands the child holds the probes only by their plastic sleeves, first touches one to the other to see that the bulb lights, then touches the riddle with one probe and each answer with the other. The probes touch only split pins or each other, never the holder, so the bulb stays in every path between the poles. Any change on the back waits until the adult has taken the cell out. Never link the poles directly and never use mains. If something warms up or looks damaged, the child lets go and calls the adult, who removes the cell.

Use bare metal split pins with legs of 1–2 cm. Paint or lacquer can keep the contacts apart. Legs spread sideways stay clear of the pins in the next row. Without a kit, draw the three links on the back in pencil and trace them with a finger to check each guess.

Allow about 40 minutes: 10 for the template and riddles, 10 for the pins, 5 for the links, 5 for the tester and 10 for the game. Use a scrap lid and borrow all electronics. CZK 0 is possible with reused materials. Allow roughly CZK 20 for a compatible cell and CZK 15 for the split pins. These are planning estimates, with no new purchase required.

## 📐 Model

The [assembly](scripts/electric_quiz.py) models the [lid dimensions](dimensions.yaml) in centimetres. The representative lid measures 22 × 13 × 3 cm and carries a 19 × 11 cm sheet. The two columns sit 9.00 cm apart and each row is 3.00 cm from the next. Six split-pin heads seat on the sheet above 0.21 cm card. Their legs clear each other by 2.52 cm between rows and 6.60 cm between columns. The model checks a 5.00 × 1.44 cm representative AA and that each rear clip lands on its own pin. One probe rests on question 1 and the other lies on the table, so the lamp is dark. Electrical continuity, physical build, print and family trials remain pending.

## 📚 Sources

- [Education Above All](https://resources.educationaboveall.org/sites/default/files/resources/attachments/2023-11/Level%203_Building%20An%20Electrifying%20Quiz%20Board.docx.pdf) has learners match questions to answers and check whether a bulb lights when the circuit closes.[^5] This design gives three child-chosen pairs on a box lid and a classroom bulb kit with fitted leads.
- [OpenStax on electric hazards](https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body) describes short circuits and how wet skin lowers resistance. Dry surfaces, classroom-rated equipment and disconnected power during adjustments are design choices of this lab.
- [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) gives the voltage and representative dimensions of an AA cell.[^6]

## 🔬 Checked science

- Current flows through the bulb only along a closed path, so the bulb lights when the pair is linked on the back and stays dark across a gap.[^1]
- A torch switch interrupts or completes the same kind of path.[^7]
- Metals such as the split pins let charge move through them easily.[^2]
- A short circuit is a low-resistance path across a source, so the holder poles are never linked directly.[^3]
- Wet skin has a much lower resistance, so the table, hands and parts stay dry.[^4] The page treats 120 V mains; the card uses a single 1.5 V AA and never mains.

## 📝 Changelog

- **v4.1** — Clarify the adult help, the challenges, the troubleshooting, steps 3 and 4 and building step 4. Correct the English wording of the simpler start and step 2. Redraw the troubleshooting pictures, the walkthrough and building picture 2. Let the child hold the probes by their plastic sleeves while an adult fits and removes the battery.
- **v4.0** — Add a simpler start and a link to *A bulb circuit*. Set the suggested age to 7–12 instead of 8–12. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Two themes for one quiz* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Electric quiz* and revise the trial instructions.
- **v1.1** — Cite Education Above All for the matching quiz circuit.
- **v1.1** — Add an awl or skewer for piercing the card, and add checked-science sources.
- **v1.0** — Reuse shared 3D helpers for rounded electrical contacts, insulated leads and single-axis mesh measurements.
- **v1.0** — Introduce *Electric quiz* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^5]: Building An Electrifying Quiz Board, Education Above All. <https://resources.educationaboveall.org/sites/default/files/resources/attachments/2023-11/Level%203_Building%20An%20Electrifying%20Quiz%20Board.docx.pdf>. "Place the needles to the correct question and answer and check if the bulb lights up." Fetched 2026-12-24.

[^6]: Energizer E91 product datasheet, Energizer. <https://data.energizer.com/pdfs/E91_Max_EU.pdf>. "Nominal Voltage: 1.5 volts". Fetched 2026-12-24.

[^1]: College Physics 2e, 20.1 Current, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-1-current>. "A closed path for current to flow through is supplied by conducting wires connecting a load to the terminals of a battery." Fetched 2026-12-15.

[^7]: The flashlight: A simple electrical circuit, Figure 21–2, Georgia State University. <https://physics.gsu.edu/hsu/LCh21.pdf#page=4>. "When the switch is in the open position the circuit is “broken,” and no charge can flow." Fetched 2026-12-24.

[^2]: College Physics 2e, 18.2 Conductors and Insulators, OpenStax. <https://openstax.org/books/college-physics-2e/pages/18-2-conductors-and-insulators>. "Some substances, such as metals and salty water, allow charges to move through them with relative ease." Fetched 2026-12-15.

[^3]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "A short circuit is an undesired low-resistance path across a voltage source." Fetched 2026-12-15.

[^4]: College Physics 2e, 20.6 Electric Hazards and the Human Body, OpenStax. <https://openstax.org/books/college-physics-2e/pages/20-6-electric-hazards-and-the-human-body>. "When wet, salts go into ion form, lowering the resistance significantly." Fetched 2026-12-15.
