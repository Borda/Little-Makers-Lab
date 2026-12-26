# 💧 Hydraulic lift

Predict and measure the rise of a card lift cab after moving 1, 2 and 3 ml of water between two matching oral dosing syringes. The floor of the cab is the platform of the question. The child draws the ground floor and three floors on a folded card tower beside the cab, then measures each floor up from the ground floor, so nothing has to be subtracted. Use the same ground floor, both barrels, tubing, cab and card passenger. Connected vessels compare still open water levels. This closed circuit uses water to move a piston.

## 📚 Sources and setup

- A raised piston receives the volume displaced by the other piston. Equal bore areas give equal travel in an ideal, liquid-filled circuit. Bubbles, sticking, compliant tubing and leaks can change the measured rise. [OpenStax, Pascal’s Principle and Hydraulics](https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics), [University of California, Santa Barbara, hydraulic lift demonstration](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/36.30.html)
- A water-filled pair of syringes can drive a moving part. The cab here rides directly on one plunger. Over the tray, the child fills A from a bowl, purges the 24 cm hose, refills A with the hose end under water and presses it to 7 ml. Lay A on the tray with the hose end still in the bowl, so both hands are free. Seat B fully and connect it under water. An adult checks both joints. All card work comes first, while everything is dry. Dry the syringes, tube and tray before taping the barrels, because tape does not hold on wet plastic. Tip the box away from you so that its near wall faces up and rest the wings of both 10 ml barrels on its top edge. Press A to 6 ml before drawing the ground floor. The card passenger weighs well under a gram and stays inside for every reading. It comes out only while a finger presses the cab back down. For the optional wider B, start again with the same A, hose, cab, tower and box. [TeachEngineering fluid forces activity](https://www.teachengineering.org/activities/rice-3008-fluid-forces-bridges-hydraulic-systems-activity)
- Use only clean, needle-free syringes and cold water on an indoor table, with adult assistance. Keep faces clear of the ends. Stop if a joint moves, a plunger sticks or water escapes. Dry any spill before restarting. [Czech State Health Institute home injury prevention](https://epoz.szu.cz/wp-content/uploads/2023/03/Prevence-%C3%BAraz%C5%AF-v-dom%C3%A1cnosti.pdf#page=17)
- The family approved borrowing the two dedicated oral dosing syringes with fitting soft tubing. Check actual dispenser tip geometry and use a close fit. Example 4/6 mm aquarium tubing was listed at CZK 19 per metre. A reused cereal box, tape, glue and water are estimated at under CZK 10 per run. The 500 g of rice stays in its bag and goes back to the kitchen. No purchases recorded.

## 📐 Geometry

**Design assumption: measure the real syringe bore.** The model uses a 19.05 mm bore for the optional 20 ml syringe B. The [NE-1000 User Manual, §12.7](https://store-j604a37zk5.mybigcommerce.com/content/pdfs/NE-1000_Syringe_Pump_User_Manual.pdf#page=55) from New Era Pump Systems lists an inside diameter of 19.05 mm for B-D and 20.05 mm for HSW Norm-Ject at the same 20 ml capacity. Table checked 2026-12-16. The table below uses the model bore. The guide prints no expected rise, because the family's syringe bore remains unmeasured. The other dimensions below are estimates for a straight, central Luer-slip tip in this mounting position.

Before trying the optional syringe, have an adult check the following measurements.

- Measure the bore or the length of the graduated stroke (about 7.02 cm over 20 ml). Check the 0.10 cm barrel wall, 8.00 cm seal-to-pad shaft and 0.16 cm pad thickness.
- Check the tip outside diameter (0.42 cm) and 0.60 cm of snug engagement with the soft 0.40 cm ID, 0.60 cm OD hose. Only use a compatible, needle-free slip tip. Skip the swap if the tube slips or needs force.
- Measure from the tray floor to the tip end (8.65 cm), barrel base (9.55 cm), zero mark (9.95 cm), flange top (17.65 cm) and tape centres (10.05 and 15.20 cm). Keep the tips level and the 12 cm spacing along the box face. Check both plungers move freely.

`make model hydraulic-lift` measures both assemblies. The matching 10 ml pair is visible in the opening. Switch the outlet collections in Blender to inspect the alternative. The two measured mesh radii give the piston areas. The volume swept by A equals the rise of B times its area (1 ml = 1 cm³). The hose is already full when moving A from 7 to 6 ml puts 1 ml in B. Draw a fresh ground floor at that point. Read A at 5, 4 and 3 ml for cumulative transfers of 1, 2 and 3 ml.

| Outlet B | Bore (mm) | Cab edge at start (cm) | Rise at 1 ml (mm) | Rise at 2 ml (mm) | Rise at 3 ml (mm) | Cab edge at end (cm) | Hose clearance (cm) |
| -------- | --------: | ---------------------: | ----------------: | ----------------: | ----------------: | -------------------: | ------------------: |
| 10 ml    |     15.00 |                  17.02 |              5.66 |             11.32 |             16.98 |                18.71 |                0.37 |
| 20 ml    |     19.05 |                  18.25 |              3.51 |              7.02 |             10.53 |                19.30 |                0.38 |

Both model hoses measure 24.00 cm with 0.60 cm insertion at each end. The wider barrel sits about 2 mm farther forward. The reading edge is the lower edge of the cab.

- **Cab.** A strip 24 × 4 cm folds into an open cab 4 cm wide, 4 cm deep and 6 cm high. Its first and last parts form a double floor. The round end of plunger B sits between them and the rod stands in a slot 15 × 25 mm, so nothing is taped to the wet plunger and the cab comes off for drying or for the wider syringe. The slot suits a round end 17–24 mm wide on a rod up to 14 mm wide. Above 20 mm the glued strip keeps the cab up to 2 mm off centre, towards the child. The model takes the end as 18.4 mm. Measure the real one.
- **Clearance.** The tower stands 2 cm behind the front wall. Straight, the cab stands 0.85 cm in front of the tower. Turned by 45 degrees, its corner comes within 0.2 mm of the tower with the 10 ml pair and 2.2 mm with the wider B, so in real card a turned cab can touch it. Step 7 has the child check the gap.
- **Tower.** One card 26 × 11 cm hangs by a cut on the top edge of the box, which sets its height. A flap 6 × 15 cm is glued and taped to the side of the box. The folded edges stiffen the upper part. Its lower edge stays 1 cm above the tray.
- **Weight.** A push on A lands 0.85 cm in front of the base. With 500 g of rice in the box, the model tips at 23 N. An empty box of about 50 g would tip at about 2 N. A gentle push is assumed to be 10 N and has not been measured.
- **Water.** Plastic tape covers the bottom of the box. Both tube joints hang over the tray, below the cab and in front of the tower flap.

Check the real travel, seals, tape, cab, tower and tray clearance before comparing readings. Air, tube expansion and friction can affect the result. Nobody has built this version yet. Physical and child trials remain pending.

## 🔬 Checked science

- Water is nearly incompressible, so a hydraulic system passes a push through the liquid from one piston to the other.[^1] Real water compresses very slightly, and soft tubing or a trapped bubble gives a little, so the measured rise can be smaller than the ideal.
- A piston with a larger area rises less for the same amount of water. Displaced volume equals piston area times travel. For example, a piston with nine times the area rises 1 cm when the narrow one moves 9 cm.[^2] This ideal model neglects friction, bubbles and tube expansion.
- A hydraulic jack lifts a car this way (the new everyday example on the card, replacing a barber's chair, which no allowed source covered).[^3]

## 📝 Changelog

- **v6.1** — Keep the bubbles inside the hose in the first fault picture.
- **v6.0** — Turn *Hydraulic lift* into a lift with a cab, a card passenger and a pointed tower. The plunger of B slides into a slot under the cab without tape. Hang the tower on the edge of the box, weigh the box down with 500 g of rice and cover its bottom with tape. Do all card work before the water. Redraw the pictures and set the time to 35–65 minutes.
- **v5.0** — Add a simpler start and a link to *Hydraulic arm*. Set the suggested age to 7–12 instead of 8–12. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v4.0** — Show how to prime the lift, set the starting height and measure each rise.
- **v3.0** — Add family play and discovery tasks to *Hydraulic lift* and revise the trial heading.
- **v2.0** — Document how displaced volume and piston area determine lift travel.
- Drop the tubing shop address and keep the listed price.
- Cite the syringe table and identify the bore as model-specific.
- **v2.0** — Add a 20 ml syringe challenge, measurement tables and model checks, and replace the barber chair example.
- **v1.0** — Introduce *Hydraulic lift* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: CSC 297 Robot Construction: Actuators, University of Rochester. <https://www.cs.rochester.edu/u/nelson/courses/csc_robocon/robot_manual/actuators.html>. "hydraulics use effectively incompressible liquids, while pneumatics use compressible gasses." Fetched 2026-12-20.

[^2]: 36.30 -- Hydraulic lift, University of California, Santa Barbara. <https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/36.30.html>. "for every inch you raise the platform, you must press the disc down nine inches." Fetched 2026-12-20.

[^3]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "A hydraulic jack is used to lift heavy loads, such as the ones used by auto mechanics to raise an automobile." Fetched 2026-12-15.
