# 🛥️ Paddle boat

Ages 7–12 with an adult for two short jobs, about 40 minutes. Which way will a carton boat go when you wind the paddle at its stern with the top towards the bow? The child winds the paddle ten times one way, lets go and watches which way the boat moves, then repeats with the paddle wound the other way. The [boat with a rudder](../raft-rudder/README.md) in the same chapter steers a pushed boat. The [rubber band car](../rubber-band-car/README.md) compares how far it goes for more winding. The [water wheel](../water-wheel/README.md) is turned by water. Here the paddle turns, pushes water and the water pushes the boat. Only the winding direction changes, so the child can see that the boat moves opposite to the water the lower blade pushes.

## 🧪 Family trial

Build at a table, test in a bathtub with nobody in it or in a long plastic basin on the floor. Provide one clean, empty 1 l square-edged milk or juice carton with a cap, two 25 cm bamboo skewers, one rubber band about 6 cm long when lying flat, waterproof tape, scissors, a ruler, a waterproof marker, a towel and the printed template.

1. Close the cap and lay the carton flat on its broad side. An adult cuts away the top wall along its edges, then snips the points off both skewers, leaving about 24 cm. The end with the cap is the bow. The child draws an eye near it on both sides, so the front stays obvious.
2. The child traces the 6 × 8 cm paddle from the template on the removed wall, copies the middle line, colours one half on both faces and cuts it out. The coloured half makes the turns easy to count.
3. Hold the 2 × 14 cm strip from the template against the side, with its bottom edge at the bottom of the carton and its line at the stern. Draw along its top edge on both sides. Mark each skewer 7 cm from one end.
4. Lay a skewer on the line with its mark at the stern. Tape it on with two pieces. Tape the second skewer to the other side and check from the stern that both ends are level.
5. Wrap a strip of tape about 1 cm wide round the rear end of each skewer as a stop. Keep the face away and stretch the rubber band over both skewers just inside the stops, 6 cm behind the stern.
6. Slide the paddle between the two sides of the band, coloured half up, to the middle line. Tape the band to it on both faces, so the paddle can neither fall out nor slip. Turn it with a finger and check that it misses the stern and both skewers.
7. Run 6 cm of water into the tub with an adult beside you. Predict, then turn the paddle 10 times with the coloured half going over the top towards the bow. Hold the paddle, put the boat in the middle, let go of the hull and then of the paddle without pushing. Record which way it goes. Repeat with the top moving towards the stern, then towards the bow again. Keep the number of turns, the start and the release the same.

**When it goes wrong.** A crooked paddle means that one skewer sits lower than the other. A paddle that hits the stern is held off its middle line. The guide shows both faults with a remedy.

**Levels.** A younger child draws the eyes and counts down to the launch. Ages 7–9 choose a harbour ahead or behind and work out the winding. Ages 10–12 make the 6 × 6 cm paddle from the rest of the top wall and compare how far the boat travels.

The repeat shows whether the same winding always gives the same direction. A friend can predict a direction, then the child winds, releases and points to the lower blade to explain what they saw. The boat dries on a shelf with the paddle left in the band, unwound.

**Why it moves.** When the child lets go, the twisted band turns the wheel back the opposite way. Only the lower blade reaches the water. It pushes the water one way and the water pushes the blade, and with it the boat, the other way. OpenStax illustrates the same pair of forces with a swimmer pushing off a pool wall. The child then pushes water with a palm and feels the water push back. The card states the cause, not which winding wins, so the child finds the answer by testing.

**Safety.** Strongly recommend adult help with water even indoors. Stay close throughout, keep the basin on the floor and run only a few centimetres of water. For supervision around water at home, follow the American Academy of Pediatrics policy statement *Prevention of Drowning*. Empty the tub or basin straight after play and wipe up spills. Never take this boat to a pond, river or pool. Only the adult opens the carton and cuts the skewer points. The child cuts the paddle from the loose wall with scissors. Keep the rubber band and cut-off skewer points away from children under three.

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
| Smallest paddle gap to the stern (cm)       | 2.00      |
| Smallest paddle gap to each skewer (cm)     | 1.75      |
| Lower blade depth below the water (cm)      | 2.19      |
| Lower blade tip above the basin floor (cm)  | 3.81      |
| Depth of the smaller 6 × 6 cm paddle (cm)   | 1.19      |

The paddle was checked every 15° through half a turn. The band sits above the water, so only the lower blade pushes. The band crosses the gap between the skewer ends behind the stern, holds the paddle at its middle under two pieces of tape and stays clear of the hull.

The paddles keep their size on the printed sheet, because the large one already comes within 2 cm of the skewers and the stern and both must come out of one 19.5 × 9.5 cm wall. The strip only has to carry the 7 cm and 2 cm marks.

The checks establish static fit. Trim from the overhanging stern, the hold of the wet tape, how many turns the band holds, thrust and the direction and distance the boat travels need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- When something pushes water backwards, the water pushes it forwards, so a paddle blade pushing water one way pushes the boat the other way.[^1][^2] The seamanship guide describes boat propellers and OpenStax states the law. A paddle in a basin uses the same pair of forces. The card claims the cause, not which winding direction wins.
- A twisted rubber band stores energy and gives it back when it untwists, which turns the wheel back.[^3] The source names twisting as a way to store elastic energy; how many turns this band holds is for the physical trial.
- Young children must never be left alone near water, even for a moment, and an adult with swimming skills stays within arm's length.[^4] This is why the card asks for an adult at the water and allows only a bathtub or basin.
- Small objects are a choking risk for young children, so the rubber band, tape and cut-off skewer points stay out of their reach.[^5]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Boat with a rudder*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v3.0** — Add the printable *Paddle and skewer positions* sheet and expand the illustrated build to 8 steps.

- **v2.0** — Add family play and discovery tasks to *Paddle boat* and revise the trial instructions.

- **v1.0** — Explain the paddle’s reaction force using Newton’s third law.

- Drop the cutting and craft supervision sources, with the claims they backed under checked science.

- Source the loose-parts and skewer precautions.

- **v1.0** — Cite the California seamanship manual for thrust in water.

- **v1.0** — Introduce *Paddle boat* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 4.4 Newton’s Third Law of Motion: Symmetry in Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-4-newtons-third-law-of-motion-symmetry-in-forces>. "the first body experiences a force that is equal in magnitude and opposite in direction" Fetched 2026-12-20.

[^2]: Understanding Propellers and Rudders, The Art of Seamanship, chapter 9, California State Parks. <https://www.parks.ca.gov/pages/28702/files/Section%203%20-%20The%20Art%20of%20Seamanship%20-%20Chapter%209.pdf>. "creates an opposite forward thrust at the propellers" Fetched 2026-12-15.

[^3]: 6.3 Potential Energy, Engineering LibreTexts (Berea College). <https://eng.libretexts.org/Courses/Berea_College/Energy_and_Environment/06:_Energy/6.03:_Potential_Energy>. "This is the energy stored in something that is stretched, compressed, or twisted." Fetched 2026-12-15.

[^4]: AAP releases updated drowning prevention recommendations, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/news/Pages/AAP-releases-updated-drowning-prevention-recommendations.aspx>. "Never leave, even momentarily, young children alone or with another child while in or near bathtubs, pools, spas or standing or flowing water." Fetched 2026-12-15.

[^5]: Choking Prevention for Babies and Children, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Young children can choke easily on food or small objects that they can reach." Fetched 2026-12-15.
