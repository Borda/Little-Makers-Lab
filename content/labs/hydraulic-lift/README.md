# 💧 Hydraulic lift

Predict and measure the rise of an unloaded cardboard platform after moving 1, 2 and 3 ml of water between two matching oral dosing syringes. Use the same initial reference height, both barrels, tubing and platform. Connected vessels compare still open water levels. This closed circuit uses water to move a piston.

## 📚 Sources and setup

- A raised piston receives the volume displaced by the other piston. Equal bore areas give equal travel in an ideal, liquid-filled circuit. Bubbles, sticking, compliant tubing and leaks can change the measured rise. [OpenStax, Pascal’s Principle and Hydraulics](https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics), [University of California, Santa Barbara, hydraulic lift demonstration](https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/36.30.html)
- A water-filled pair of syringes can drive a moving part. The platform here rides directly on one plunger. Over the tray, fill A and purge the 24 cm hose before setting A to 6.8 ml. Seat B fully, wet its tip and connect it. Press A to 6 ml before reading the initial height. Keep the platform empty. For the optional wider B, start again with the same A, hose, cardboard and box. [TeachEngineering fluid forces activity](https://www.teachengineering.org/activities/rice-3008-fluid-forces-bridges-hydraulic-systems-activity)
- Use only clean, needle-free syringes and cold water on an indoor table, with adult assistance. Keep faces clear of the ends. Stop if a joint moves, a plunger sticks or water escapes. Dry any spill before restarting. [Czech State Health Institute home injury prevention](https://epoz.szu.cz/wp-content/uploads/2023/03/Prevence-%C3%BAraz%C5%AF-v-dom%C3%A1cnosti.pdf#page=17)
- The family approved borrowing the two dedicated oral dosing syringes with fitting soft tubing. Check actual dispenser tip geometry and use a close fit. Example 4/6 mm aquarium tubing was listed at CZK 19 per metre. Reused cardboard, tape and water are estimated at under CZK 10 per run. No purchases recorded.

## 📐 Geometry

**Design assumption: measure the real syringe bore.** The model uses a 19.05 mm bore for the optional 20 ml syringe B. The [NE-1000 User Manual, §12.7](https://store-j604a37zk5.mybigcommerce.com/content/pdfs/NE-1000_Syringe_Pump_User_Manual.pdf#page=55) from New Era Pump Systems lists an inside diameter of 19.05 mm for B-D and 20.05 mm for HSW Norm-Ject at the same 20 ml capacity. Table checked 2026-12-16. The card's rise of about 11 mm uses the model bore. The family's syringe bore remains unmeasured. The other dimensions below are estimates for a straight, central Luer-slip tip in this mounting position.

Before trying the optional syringe, have an adult check the following measurements.

- Measure the bore or the length of the graduated stroke (about 7.02 cm over 20 ml). Check the 0.10 cm barrel wall, 8.00 cm seal-to-pad shaft and 0.16 cm pad thickness.
- Check the tip outside diameter (0.42 cm) and 0.60 cm of snug engagement with the soft 0.40 cm ID, 0.60 cm OD hose. Only use a compatible, needle-free slip tip. Skip the swap if the tube slips or needs force.
- Measure from the tray floor to the tip end (8.75 cm), barrel base (9.65 cm), zero mark (10.05 cm), flange top (17.75 cm) and tape centres (10.15 and 15.30 cm). Keep the tips level and the 12 cm spacing along the box face. Check both plungers move freely.

`make model hydraulic-lift` measures both assemblies. The matching 10 ml pair is visible in the opening. Switch the outlet collections in Blender to inspect the alternative. The two measured mesh radii give the piston areas. The volume swept by A equals the rise of B times its area (1 ml = 1 cm³). The hose is already full when moving A from 6.8 to 6 ml puts 0.8 ml in B. Record a fresh platform height at that point. Read A at 5, 4 and 3 ml for cumulative transfers of 1, 2 and 3 ml.

| Outlet B | Bore (mm) | Platform start (cm) | Rise at 1 ml (mm) | Rise at 2 ml (mm) | Rise at 3 ml (mm) | Platform end (cm) | Hose clearance (cm) |
| -------- | --------: | ------------------: | ----------------: | ----------------: | ----------------: | ----------------: | ------------------: |
| 10 ml    |     15.00 |               17.36 |              5.66 |             11.32 |             16.98 |             19.06 |                0.47 |
| 20 ml    |     19.05 |               18.64 |              3.51 |              7.02 |             10.53 |             19.69 |                0.48 |

Both model hoses measure 24.00 cm with 0.60 cm insertion at each end. The wider barrel sits about 2 mm farther forward. The model checks the rounded 3 ml result (≈ 11 mm) against the picture guide. Only 3.1 mm remain on the 20 cm ruler in the highest pose. Check the real travel, seals, tape, ruler range and tray clearance before comparing readings. Air, tube expansion and friction can affect the result. Physical and child trials remain pending.

## 🔬 Checked science

- Water is nearly incompressible, so a hydraulic system passes a push through the liquid from one piston to the other.[^1] Real water compresses very slightly, and soft tubing or a trapped bubble gives a little, so the measured rise can be smaller than the ideal.
- A piston with a larger area rises less for the same amount of water. Displaced volume equals piston area times travel. For example, a piston with nine times the area rises 1 cm when the narrow one moves 9 cm.[^2] This ideal model neglects friction, bubbles and tube expansion.
- A hydraulic jack lifts a car this way (the new everyday example on the card, replacing a barber's chair, which no allowed source covered).[^3]

## 📝 Changelog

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
