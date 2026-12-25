# 🛥️ Boat with a rudder

Which way does the bow point when you change the angle of a rudder? This cabin boat glides after a short push. A turned blade sends water sideways, and the water pushes back on the blade. The stern swings one way and the bow swings the other. The direction of travel is a separate observation from the direction the bow points. [Discover Boating explains the steering force](https://www.discoverboating.com/resources/how-does-the-rudder-work).

## 🧪 Family trial

1. Reuse 3 cm thick rigid, non-absorbent closed-cell packaging foam. A 17 × 8 cm piece fits the 14 × 8 cm hull and the 4 × 3 cm cabin. The child cuts out the paper template, traces the hull and cabin on the foam and two 3 × 2 cm pieces, the blade and the flag, on a clean, flexible lid. They poke the cross through, mark the ends of the three rudder lines, draw them with a ruler and cut out the blade and flag with scissors.
2. Have an adult cut the foam on a board, with the child staying beside them. The adult pierces the cross, on the centreline 2 cm ahead of the stern, with a sharp 3 mm bamboo skewer and widens the hole from both sides with the tip of a sharp pencil only, until the uncut straw goes through stiffly and stays where it is turned. The full width of a pencil would make the hole too loose. They cut the skewer to 7 cm, tip included. Clear up every crumb of foam.
3. With the hull flat on the table, the child stands the cabin in the middle of the deck and pushes the skewer through the roof up to a mark 5 cm from the tip. Its point stays inside the hull. A 3 cm piece of plastic straw covers the cut end as a chimney and holds in the foam roof.
4. The child cuts 8 cm of the same 6 mm plastic straw, presses both ends flat on the table and cuts each along the middle for 2 cm. One cut through both layers makes two opposite slits, and the slits at both ends lie in one plane as long as the straw does not roll. A paper straw softens in water, so use plastic.
5. Slide the blade into the lower slits and wrap a 4 × 1 cm strip of waterproof tape around the straw onto both faces of the blade. Push the straw into the hull from below, leave 5 mm between hull and blade and check that the blade holds each angle. If it swings by itself, add one layer of tape to the straw in the hole. Slide the flag into the upper slits on the same side as the blade and tape it the same way.
6. Use a flat-bottomed plastic basin roughly 60 × 30 cm on the floor, or a bathtub with nobody inside. With an adult beside you, add 4 cm of water. Confirm that the boat sits level, the blade stays submerged and the underside clears the bottom. Stop to dry up spills and drain the container immediately after use.[^3]
7. Place the stern 5 cm from a short wall and face the middle of the basin. Predict where the bow will point for the straight setting and for matching angles left and right. Left means that the back edge of the blade and the flag point left when you look from the stern to the bow. Wait for still water each time. Push the middle of the stern, below the flag, with the same gentle fingertip stroke and let go. Record where the bow points before the boat reaches a wall. Repeat trials spoiled by waves, a loose blade or a crooked push. Invite a friend to predict a setting, launch again and use the observed turn to explain the sideways force.
8. Dry the boat and its rudder. Display it on an upturned cup under the middle of the hull, with the blade hanging free.

Plan for 35–65 minutes at ages 7–12. The adult cuts the foam, makes the hole, shortens the skewer and stays beside the water. The child does the rest. With reclaimed foam, lid and basin, the straw, skewer and tape can cost under CZK 50. Borrow the knife, scissors, ruler, marker and pencil. These are planning estimates.

The hull keeps its 14 × 8 cm size on the template so that it fits a common foam offcut and has room to glide in a 60 cm basin. Its two bow cuts meet in one point, which shows where the bow is heading.

The slits in the straw carry the turning force between the flag and the blade. The tape only keeps the pieces from sliding out, so a wet strip that loosens does not let the flag turn without the blade. The cabin is pinned and needs no tape.

## 📐 Model

The [Blender model](scripts/raft_rudder.py) checks the [dimensions](dimensions.yaml), the open basin, the straw bore through the foam, the pinned cabin and the clearance at three rudder settings. The cabin and straw share the centreline. The 8 cm wide hull has two equal bow cuts and a flat underside. The skewer goes 2 cm into the hull with 1 cm of foam below its point and ends inside the chimney. The uncut 4 cm of the straw passes 3 cm of foam and leaves 0.50 cm below the hull and 0.50 cm above the deck. In the 4 cm water depth at an illustrative 0.25 cm draft, the blade was fully submerged and cleared the bottom by 1.25 cm. At 0° and ±30°, the blade kept its gap under the hull, with its trailing edge centred or 1.35 cm to either side, and the flag stayed clear of the cabin. A 9 cm high cup with a 5 cm base leaves the blade 6.50 cm above a level shelf.

The draft and balance in the opening view are modeled. Flotation, stability, the hold of the straw in the foam, tape grip in water, steering response and child use await the family trial.

## 🔬 Checked science

- Water flowing past an angled rudder pushes the stern sideways, opposite to the direction the blade deflects the water.[^1] The source describes flow from a propeller. Here the boat glides through the water after a push.
- A rudder deflected to one side produces a sideways force at the tail that turns the vehicle about its centre.[^2] The source is for an aircraft, and the boat rudder works in the same way in water.
- Keep the basin under adult supervision even with a little water in it and empty it immediately after use.[^3] The 4 cm depth and keeping the child out of the water are design choices.

## 📝 Changelog

- **v5.0** — Turn the rudder of *Boat with a rudder* on a plastic straw with slits at both ends. Slide in a blade and an equal flag cut from a lid, so that both turn together. Pin the cabin with a skewer under a straw chimney and give the hull a pointed bow. Replace the troubleshooting, redraw the pictures and the template and set the time to 35–65 minutes.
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
