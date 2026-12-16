# 🛥️ Paddle boat

Ages 7–12 with an adult, about 40 minutes. Which way must you wind the paddle wheel at the stern of a carton boat so that it sails forwards? The child winds the wheel ten times one way, lets go and watches which way the boat moves, then repeats with the wheel wound the other way. The [boat with a rudder](../raft-rudder/README.md) in the same chapter steers a pushed boat. The [rubber band car](../rubber-band-car/README.md) compares how far it goes for more winding. The [water wheel](../water-wheel/README.md) is turned by water. Here the wheel turns, pushes water and the water pushes the boat. Only the winding direction changes, so the child can see that the boat moves opposite to the water the lower blade pushes.

## 🧪 Family trial

Build at a table, test in a bathtub with nobody in it or in a long plastic basin on the floor. Provide one clean, empty 1 l milk or juice carton, two 25 cm bamboo skewers, one rubber band about 6 cm long when lying flat, waterproof tape, scissors for the adult, a ruler and a marker.

1. Lay the carton flat on its broad side. An adult cuts away the top wall along its edges. The child marks a 6 × 8 cm rectangle on the removed wall and cuts it out as the paddle. The adult cuts the points off both skewers, leaving about 24 cm.
2. Hold a skewer against one side 2 cm above the bottom with 7 cm sticking out behind the stern. Tape it on with two strips. Tape the second skewer to the other side at the same height.
3. Wrap a little tape round the rear end of each skewer as a stop. Stretch the rubber band over both skewer ends, just in front of the tape. Slide the paddle upright between the two strands of the band, in the middle.
4. Turn the paddle with a finger and check that it misses the stern and both skewers. Run 6 cm of water into the tub with an adult beside you. Check that the boat floats level and that the lower blade reaches into the water without touching the bottom.
5. Mark a start in the middle of the tub, for example with a strip of tape on the side. Predict, then wind the wheel 10 times with the top of the paddle moving towards the bow. Hold the paddle, put the boat at the start and let go without pushing. Record which way it goes. Repeat with the top moving towards the stern, then towards the bow again. Keep the number of turns, the start and the release the same.

The repeat shows whether the same winding always gives the same direction. A friend can predict a direction, then the child winds, releases and points to the lower blade to explain what they saw. The boat dries on a shelf with the paddle left in the band.

**Why it moves.** When the child lets go, the twisted band turns the wheel back the opposite way. Only the lower blade reaches the water. It pushes the water one way and the water pushes the blade, and with it the boat, the other way. This is the same pair of forces NASA Glenn Research Center describes in its *Beginner's Guide to Aeronautics: Newton's Laws of Motion*, where an engine pushes exhaust backwards and is pushed forwards. A canoe paddle or a duck's foot does the same in water. The card states the cause, not which winding wins, so the child finds the answer by testing.

**Safety.** Strongly recommend adult help with water even indoors. Stay close throughout, keep the basin on the floor and run only a few centimetres of water. For supervision around water at home, follow the American Academy of Pediatrics policy statement *Prevention of Drowning*. Empty the tub or basin straight after play and wipe up spills. Never take this boat to a pond, river or pool. Only the adult cuts the carton and the skewer points. Keep the rubber band and cut-off skewer points away from children under three.

**Estimated budget.** About CZK 0–20 with a reused carton, skewers, a rubber band and tape from home. Borrow the scissors, ruler and marker. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/paddle_boat.py) reads [centimetres](dimensions.yaml). It treats the carton as a thin open box 19.5 × 9.5 × 6.5 cm and estimates the waterline from a planned 35 g finished boat. Running `make model paddle-boat` gave these results.

| Check                                       | Result    |
| ------------------------------------------- | --------- |
| Estimated draft (cm)                        | 0.19      |
| Band axis above the water (cm)              | 1.81      |
| Skewer length, past the stern, taped (cm)   | 24, 7, 17 |
| Band span between skewer centres (cm)       | 9.80      |
| Band loop stretch (ratio to relaxed length) | 1.71      |
| Smallest paddle gap to the stern (cm)       | 2.50      |
| Smallest paddle gap to each skewer (cm)     | 1.75      |
| Lower blade depth below the water (cm)      | 2.19      |
| Lower blade tip above the basin floor (cm)  | 3.81      |

The paddle was checked every 15° through half a turn. The band sits above the water, so only the lower blade pushes. The band crosses the gap between the skewer ends behind the stern, holds the paddle only at its middle and stays clear of the hull.

The checks establish static fit. Trim from the overhanging stern, the grip of the band on the paddle, how many turns the band holds, thrust and the direction and distance the boat travels need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- When something pushes water backwards, the water pushes it forwards, so a paddle blade pushing water one way pushes the boat the other way.[^1][^2] The seamanship guide describes boat propellers and NASA Glenn states the law. A paddle in a basin uses the same pair of forces. The card claims the cause, not which winding direction wins.
- A twisted rubber band stores energy and gives it back when it untwists, which turns the wheel back.[^3] The source names twisting as a way to store elastic energy; how many turns this band holds is for the physical trial.
- Young children must never be left alone near water, even for a moment, and an adult with swimming skills stays within arm's length.[^4] This is why the card asks for an adult at the water and allows only a bathtub or basin.
- Small objects are a choking risk for young children, so the rubber band, tape and cut-off skewer points stay out of their reach.[^5]
- The museum craft guidance calls for cutting sharp tips off barbecue skewers.[^6] The card assigns this cut to an adult.

## 📝 Changelog

- Source the loose-parts and skewer precautions.

- **v1.0** — Cite the California seamanship manual for thrust in water.

- **v1.0** — Introduce *Paddle boat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Newton's Laws of Motion, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/>. "Whenever one object exerts a force on a second object, the second object exerts an equal and opposite force on the first." Fetched 2026-12-15.

[^2]: Understanding Propellers and Rudders, The Art of Seamanship, chapter 9, California State Parks. <https://www.parks.ca.gov/pages/28702/files/Section%203%20-%20The%20Art%20of%20Seamanship%20-%20Chapter%209.pdf>. "creates an opposite forward thrust at the propellers" Fetched 2026-12-15.

[^3]: 6.3 Potential Energy, Engineering LibreTexts (Berea College). <https://eng.libretexts.org/Courses/Berea_College/Energy_and_Environment/06:_Energy/6.03:_Potential_Energy>. "This is the energy stored in something that is stretched, compressed, or twisted." Fetched 2026-12-15.

[^4]: AAP releases updated drowning prevention recommendations, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/news/Pages/AAP-releases-updated-drowning-prevention-recommendations.aspx>. "Never leave, even momentarily, young children alone or with another child while in or near bathtubs, pools, spas or standing or flowing water." Fetched 2026-12-15.

[^5]: Choking Prevention for Babies and Children, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Young children can choke easily on food or small objects that they can reach." Fetched 2026-12-15.

[^6]: Make Your Own Dinosaur Shadow Puppet, Materials, Natural History Museum of Los Angeles County. <https://nhm.org/learning-resource/make-your-own-dinosaur-shadow-puppet>. "cut the sharp ends off BBQ skewers". Fetched 2026-12-16.
