# 🛥️ Boat with a rudder

Which way does the bow point when you change the angle of a rudder? This cabin boat glides after a short push. A turned blade sends water sideways, and the water pushes back on the blade. The stern swings one way and the bow swings the other. The direction of travel is a separate observation from the direction the bow points. [Discover Boating explains the steering force](https://www.discoverboating.com/resources/how-does-the-rudder-work).

## 🧪 Family trial

1. Reuse 3 cm thick rigid, non-absorbent closed-cell packaging foam. A 17 × 8 cm piece fits the 14 × 8 cm hull and the 4 × 3 cm cabin. The child cuts out the paper template, traces the hull and cabin on the foam and the 3 × 2 cm blade on a clean, flexible lid. They poke the cross through, draw the three rudder lines and cut out the blade.
2. Have an adult cut the foam on a board, with the child staying beside them. The adult pierces a snug vertical hole with a sharp 3 mm bamboo skewer on the centreline 2 cm ahead of the stern, then shortens the skewer to 7 cm and smooths both ends. Clear up every crumb of foam.
3. The child lays the shorter edge of the blade along the end of the skewer and wraps waterproof tape around both. Push the skewer into the hole from below until a 3 mm gap remains under the hull. The skewer itself is a gauge for the gap. About 1.7 cm stays above the deck.
4. Tape the cabin to the middle of the deck. Turn the blade straight back and fold a 5 × 1 cm strip of tape around the top of the skewer as a flag in line with the blade. Test that the flag and blade turn as one and hold each angle. If the hole loosens, add one thin wrap of tape to the skewer and check that it still turns.
5. Use a flat-bottomed plastic basin roughly 60 × 30 cm on the floor, or a bathtub with nobody inside. With an adult beside you, add 4 cm of water. Confirm that the boat sits level, the blade stays submerged and the underside clears the bottom. Stop to dry up spills and drain the container immediately after use.[^3]
6. Place the stern 5 cm from a short wall and face the middle of the basin. Predict where the bow will point for the straight setting and for matching angles left and right. Left means that the back edge of the blade and the flag point left when you look from the stern to the bow. Wait for still water each time. Push the middle of the stern with the same gentle fingertip stroke and let go. Record where the bow points before the boat reaches a wall. Repeat trials spoiled by waves, a loose blade or a crooked push. Invite a friend to predict a setting, launch again and use the observed turn to explain the sideways force.
7. Dry the boat and its rudder. Display it on an upturned cup under the middle of the hull, with the blade hanging free.

Plan for 35 minutes at ages 7–12. The adult cuts the foam, pierces the hole, shortens the skewer and stays beside the water. The child does the rest. With reclaimed foam, lid and basin, consumables can cost under CZK 50. Borrow the knife, scissors, ruler and marker. These are planning estimates.

The hull keeps its 14 × 8 cm size on the template so that it fits a common foam offcut and has room to glide in a 60 cm basin.

## 📐 Model

The [Blender model](scripts/raft_rudder.py) checks the [dimensions](dimensions.yaml), the open basin, the actual shaft bore through the foam and the clearance at three rudder settings. The cabin and shaft share the centreline. The 8 cm wide hull has equal bow cuts and a flat underside. In the 4 cm water depth at an illustrative 0.25 cm draft, the blade was fully submerged and cleared the bottom by 1.45 cm. At 0° and ±30°, the blade had 0.30 cm of space under the hull, with its trailing edge centred or 1.45 cm to either side. The blade ends level with the skewer. A 9 cm high cup with a 5 cm base leaves the blade 6.70 cm above a level shelf.

The draft and balance in the opening view are modeled. Flotation, stability, tape grip in water, steering response and child use await the family trial.

## 🔬 Checked science

- Water flowing past an angled rudder pushes the stern sideways, opposite to the direction the blade deflects the water.[^1] The source describes flow from a propeller. Here the boat glides through the water after a push.
- A rudder deflected to one side produces a sideways force at the tail that turns the vehicle about its centre.[^2] The source is for an aircraft, and the boat rudder works in the same way in water.
- Keep the basin under adult supervision even with a little water in it and empty it immediately after use.[^3] The 4 cm depth and keeping the child out of the water are design choices.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Sail car*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Hull and rudder settings* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Boat with a rudder* and revise the trial heading.
- **v1.2** — Cite the New York vessel guide for the sideways push on the stern.
- **v1.2** — Replace inaccessible sources for *Boat with a rudder* and update the supporting notes.
- **v1.2** — Rewrite the rudder reason and steps, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Boat with a rudder* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Water Safety Tips, U.S. Consumer Product Safety Commission, publication 210, p. 2. <https://www.cpsc.gov/s3fs-public/210.pdf#page=2>. "Never leave a container such as a bucket with even a small amount of liquid unattended. When finished using a container, empty it immediately." Fetched 2026-12-15.

[^1]: Public Vessel Operator’s Study Guide, Rudders, New York State Parks, Recreation and Historic Preservation. <https://parks.ny.gov/sites/default/files/VesselOperatorsLicenseGuide2024.pdf#page=14>. "Moving the rudder to the right deflects the discharge current to the right, thus forcing the stern to the left." Fetched 2026-12-20.

[^2]: Pilot’s Handbook of Aeronautical Knowledge, Federal Aviation Administration, chapter 6, Rudder, figure 6-15. <https://www.faa.gov/sites/faa.gov/files/08_phak_ch6.pdf>. "When the rudder is deflected into the airflow, a horizontal force is exerted in the opposite direction." Fetched 2026-12-20.
