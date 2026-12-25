# 🧊 Ice on metal and wood

Which surface shows a puddle beside the ice first? The child touches both surfaces, predicts, watches each pair and draws a drop for the winner, so nobody has to read or write numbers to take part. Children of 7 and over add the times in seconds. Ages 4–12 and 25 minutes are estimates with the ice already frozen and both surfaces at room temperature.

## 🧪 Family trial

1. Choose a level indoor table away from sunlight and heaters. Start with a dry metal tray and a dry wooden board of similar size that have been in the room for some time. The child touches both and says which feels colder.
2. Keep six matching cubes in the freezer until needed. For each trial an adult places a fresh pair simultaneously, flat faces down, one in the centre of each surface. Start at contact.
3. Watch for 120 seconds for water extending beyond a cube. A dark wet patch on the wood counts, because wood can soak the water up. Draw a drop for the surface that shows water first. Both can earn a drop when they tie. Leave the row empty when neither shows water. For the measured version, write each first sighting in seconds from the same start.
4. An adult puts the ice in a bowl. The child dries both surfaces and waits 5 minutes so that they warm up again. Reset the stopwatch each time. Run three pairs in all. The 5 minutes are a design choice and have not been measured. Wait longer if the tray still feels colder than at the start. For the plate challenge, use two more fresh cubes of the same size.

[Yale’s Melting Blocks demonstration](https://yppsweb2.its.yale.edu/physics/demos/demomain.asp?id=4B40.10&record=Back&task=viewdemo) compares ice on aluminium and plastic at the same starting temperature. This card compares metal and wood. The [University of Oregon demonstration](https://pages.uoregon.edu/physdemo/Additional_Resources/Lund_Writeups/ConductionPlates.html) explains why room-temperature metal can deliver heat to ice more rapidly than an insulator. The arrows in the drawing show this difference qualitatively.

The 120-second window is a design choice for observing the first puddle. [Wood can absorb water](https://extension.oregonstate.edu/catalog/pub/em8600). Surface finish, contact area, thickness and heat capacity can all affect this comparison. The observations describe these two objects and cannot give a numerical thermal conductivity.

## 🧑 Safety and supplies

Stay with the child throughout. The adult handles the ice and keeps it away from mouths because [small, hard objects pose a choking risk](https://www.nhs.uk/baby/first-aid-and-safety/first-aid/how-to-stop-a-child-from-choking/). The child touches only dry surfaces at room temperature. Use smooth edges. Stop and dry spills immediately. Follow the [family water guidance](../../guide/langs/en.md).

Estimated extra cost is CZK 0–5 for ice made at home. Reuse or borrow a tray or baking sheet, a chopping board, a plate, a bowl, a dry cloth, a pencil and a stopwatch or clock with a second hand. No purchases or retail price checks are assumed.

## 📐 Model

The [Blender assembly](scripts/melting_ice.py) uses [illustrative dimensions in centimetres](dimensions.yaml). All three trials start with the same geometry. The model check measured two 3 cm cubes centred on 14 × 16 cm surfaces, 2 cm apart. The ice touches the metal at 0.2 cm above the counter and the wood at 1.4 cm. The closest tray lip is 5.2 cm from the ice and the closest board edge is 5.5 cm away.

The static scene checks placement only. Heat flow, puddle visibility, timing, physical trials and completion by children remain unverified.

## 🔬 Checked science

- Heat flows from a warmer object into a colder one because of the temperature difference, so heat flows from each surface into the ice.[^1]
- Metals such as aluminium are good heat conductors, so the ice on metal gets heat faster.[^2] The demonstration compares aluminium with plastic, not with wood, and a tray of steel conducts less well than aluminium, so the order holds but the size of the gap depends on your tray.
- At the same room temperature metal feels colder than wood, because touch senses how fast heat leaves the finger. Metal parts of a chair show it.[^6]
- Wood is a poor heat conductor, so the ice on wood gets heat slowly.[^3]
- Wood takes up and gives off water, which is why a dark wet patch on the board counts as a puddle.[^4] The source does not say how much this changes the melting time here.
- A small hard object can block a child's airway, so an adult handles the ice.[^5] The NHS page names marbles, beads and button batteries, not ice, so the 3 cm cube is a precaution.

## 📝 Changelog

- **v3.1** — Clarify the supplies. Correct the English wording of the explanation and the adult help. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Thermometer in ice*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Ice on metal and wood* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Ice on metal and wood* and update the supporting notes.
- **v1.1** — Add checked-science sources and a choking precaution, and clarify the timing and reason wording.
- **v1.0** — Introduce *Ice on metal and wood* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "heat is transferred from the drink to the ice due to the difference in temperatures". Fetched 2026-12-15.

[^2]: Conduction Plates, University of Oregon Physics Demonstrations. <https://pages.uoregon.edu/physdemo/Additional_Resources/Lund_Writeups/ConductionPlates.html>. "The “cold” block is aluminum and has a much greater ability to transfer heat to the ice cube or the hand." Fetched 2026-12-15.

[^6]: Conduction Plates, University of Oregon Physics Demonstrations. <https://pages.uoregon.edu/physdemo/Additional_Resources/Lund_Writeups/ConductionPlates.html>. "Metal parts of the chair compared to wood or cloth. Which feels colder? Touch measure rate of heat transfer, not temperature." Fetched 2026-12-23.

[^3]: College Physics 2e, section 14.5 Conduction, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "insulators of electricity (wood, plastic, and rubber) are poor heat conductors". Fetched 2026-12-15.

[^4]: Wood and Moisture Relationships (EM 8600), Oregon State University Extension. <https://extension.oregonstate.edu/catalog/pub/em8600>. "Even after being dried, solid wood products shrink and swell as they lose or gain moisture." Fetched 2026-12-15.

[^5]: How to stop a child from choking, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/first-aid/how-to-stop-a-child-from-choking/>. "are just the right size to get stuck in a child's airway and cause choking". Fetched 2026-12-15.
