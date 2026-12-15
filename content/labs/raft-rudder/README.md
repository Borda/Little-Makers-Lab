# 🛥️ Boat with a rudder

Which way does the bow point when you change the angle of a rudder? This cabin boat glides after a short push. A turned blade sends water sideways, and the water pushes back on the blade. The stern swings one way and the bow swings the other. The direction of travel is a separate observation from the direction the bow points. [Discover Boating explains the steering force](https://www.discoverboating.com/resources/how-does-the-rudder-work).

## 🧪 Family trial

1. Reuse 3 cm thick rigid, non-absorbent closed-cell packaging foam. A 17 × 10 cm blank fits the 14 × 8 cm hull, 4 × 3 cm cabin and two 7 × 2 cm display rails. Give the child a ruler and marker to lay out the parts and design the cabin windows, roof pattern and boat name.
2. Have an adult make two matching 3 × 3 cm corner cuts at the bow and prepare a snug vertical hole through the centreline 1 cm ahead of the stern. Have them cut a 3 × 2 cm blade from a clean, flexible lid and round its corners. Use a straight 3 mm bamboo skewer cut to 6 cm with both ends smoothed. Dry the parts before taping.
3. Tape the cabin in the middle. Insert the skewer until 1 cm remains above the deck. Tape the blade's front edge to the exposed shaft beneath the hull, leaving about 3 mm below the hull so it can turn. Fold a short strip of tape around the top as a pointer parallel to the blade. Mark the centre of the stern with a dot. Test that the pointer and blade turn as one and hold each selected angle. If the hole loosens, add one thin wrap of tape to the shaft and check that it still turns.
4. Use a flat-bottomed plastic basin roughly 60 × 30 cm on the floor, or a bathtub with nobody inside. With an adult beside you, add 4 cm of water. Confirm that the boat sits level, the blade stays submerged and the underside clears the bottom. Stop to dry up spills and drain the container immediately after use.[^3]
5. Pick a start line near one end and face the far end. Predict the first heading of the bow for the straight setting and for matching angles left and right. Wait for still water each time. Start from the line with the bow facing straight ahead and push at the stern dot with the same gentle fingertip stroke. Record where the bow points before the boat reaches a wall. Repeat trials spoiled by waves, a loose blade or a crooked push. Invite a friend to predict a setting, launch again and use the observed turn to explain the sideways force.
6. Dry the boat and its rudder. Set the hull on the two rails, lengthwise and evenly spaced under its middle. Keep the hanging blade clear of the shelf. Return the boat to the same basin for another demonstration.

Plan for 35 minutes at ages 7–12 with an adult. With reclaimed foam, lid and basin, consumables can cost under CZK 50. Borrow the knife, scissors, ruler and marker. These are planning estimates.

## 📐 Model

The [Blender model](scripts/raft_rudder.py) checks the [dimensions](dimensions.yaml), the open basin, the actual shaft bore through the foam and the clearance at three rudder settings. The cabin and shaft share the centreline. The 8 cm wide hull has equal bow cuts and a flat underside. In the 4 cm water depth at an illustrative 0.25 cm draft, the blade was fully submerged and cleared the bottom by 1.45 cm. At 0° and ±30°, the blade had 0.30 cm of space under the hull, with its trailing edge centred or 1.45 cm to either side. The two 3 cm high display rails leave 0.70 cm above a level shelf.

The draft and balance in the opening view are modeled. Flotation, stability, tape grip in water, steering response and child use await the family trial.

## 🔬 Checked science

- The water flowing past the hull is what turns the boat once the rudder is angled.[^1] The card's picture of water hitting the blade and pushing the stern aside is a simplified model. The source says the rudder sets the hull at an angle to the flow.
- A rudder deflected to one side produces a sideways force at the tail that turns the vehicle about its centre.[^2] The source is for an aircraft, and the boat rudder works in the same way in water.
- Keep the basin under adult supervision even with a little water in it and empty it immediately after use.[^3] The 4 cm depth and keeping the child out of the water are design choices.

## 📝 Changelog

- **v1.2** — Replace inaccessible sources for *Boat with a rudder* and update the supporting notes.
- **v1.2** — Rewrite the rudder reason and steps, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Boat with a rudder* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Water Safety Tips, U.S. Consumer Product Safety Commission, publication 210, p. 2. <https://www.cpsc.gov/s3fs-public/210.pdf#page=2>. "Never leave a container such as a bucket with even a small amount of liquid unattended. When finished using a container, empty it immediately." Fetched 2026-12-15.

[^1]: Ship Maneuverability, Chapter 9, United States Naval Academy. <https://www.usna.edu/NAOE/_files/documents/Courses/EN400/02.09%20Chapter%209.pdf>. "It is a common misconception that the rudder turns a ship. In fact, the rudder is analogous to the flaps on an aircraft wing." Fetched 2026-12-15.

[^2]: Rudder - Yaw, NASA Glenn Research Center. <https://www.grc.nasa.gov/www/k-12/VirtualAero/BottleRocket/airplane/rud.html>. "With greater rudder deflection to the left as viewed from the back of the aircraft, the force increases to the right." Fetched 2026-12-15.
