# 💧 Hydraulic lift

Predict and measure the rise of an unloaded cardboard platform after moving 1, 2 and 3 ml of water between two matching oral dosing syringes. Use the same initial reference height, both barrels, tubing and platform. Connected vessels compare still open water levels. This closed circuit uses water to move a piston.

## 📚 Sources and setup

- A raised piston receives the volume displaced by the other piston. Equal bore areas give equal travel in an ideal, liquid-filled circuit. Bubbles, sticking, compliant tubing and leaks can change the measured rise. [OpenStax, Pascal’s Principle and Hydraulics](https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics), [NASA equal-volume explanation](https://www.grc.nasa.gov/www/k-12/WindTunnel/Activities/Pascals_principle.html)
- A water-filled pair of syringes can drive a moving part. The platform here rides directly on one plunger. Over the tray, fill A and purge the 24 cm hose before setting A to 6.8 ml. Seat B fully, wet its tip and connect it. Press A to 6 ml before reading the initial height. Keep the platform empty. For the optional wider B, start again with the same A, hose, cardboard and box. [TeachEngineering fluid forces activity](https://www.teachengineering.org/activities/rice-3008-fluid-forces-bridges-hydraulic-systems-activity)
- Use only clean, needle-free syringes and cold water on an indoor table, with adult assistance. Keep faces clear of the ends. Stop if a joint moves, a plunger sticks or water escapes. Dry any spill before restarting. [Czech State Health Institute home injury prevention](https://epoz.szu.cz/wp-content/uploads/2023/03/Prevence-%C3%BAraz%C5%AF-v-dom%C3%A1cnosti.pdf#page=17)
- The family approved borrowing the two dedicated oral dosing syringes with fitting soft tubing. Check actual dispenser tip geometry and use a close fit. Example 4/6 mm aquarium tubing was listed at CZK 12 per metre. Reused cardboard, tape and water are estimated at under CZK 10 per run. No purchases recorded. [Czech tubing listing](https://www.sklorex.cz/hadicka-silikonova-bila-1-m/)

## 📐 Geometry

**ASSUMED, not measured: bore assumed, measure the real syringe with a ruler.** The card tells the child to measure the 20 ml syringe's width and shows its rise as about 11 mm (≈), valid only for the assumed bore. The optional 20 ml B uses a 19.05 mm bore, a typical nominal value for a BD 20 ml syringe in syringe pump diameter tables (reference to check against the actual product: New Era Pump Systems, *NE-1000 Programmable Single Syringe Pump User’s Manual*, syringe diameters). The table could not be checked live. Capacity alone does not determine bore. All other dimensions below are design estimates for a straight, central Luer-slip tip and this mounting position. No fit with the family's oral dispensers is implied.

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

- Water is nearly incompressible, so a hydraulic system passes a push through the liquid from one piston to the other.[^1] The source says incompressible; real water compresses very slightly, and soft tubing or a trapped bubble gives a little, so the measured rise can be smaller than the ideal.
- A piston with a larger area rises less for the same amount of water: in the source's lift a piston with 10 times the area rises 1 inch while the narrow one moves 10 inches.[^2] Those are ideal numbers; real syringes add friction, bubbles and tube expansion.
- A hydraulic jack lifts a car this way (the new everyday example on the card, replacing a barber's chair, which no allowed source covered).[^3]

## 📝 Changelog

- **v2.0** — Add a 20 ml syringe challenge, measurement tables and model checks, and replace the barber chair example.
- **v1.0** — Introduce *Hydraulic lift* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Pascal's Principle and Hydraulics, NASA Glenn Research Center. <https://www.grc.nasa.gov/www/k-12/WindTunnel/Activities/Pascals_principle.html>. "Hydraulic systems use a incompressible fluid, such as oil or water, to transmit forces from one location to another within the fluid." Fetched 2026-12-15.

[^2]: Pascal's Principle and Hydraulics, NASA Glenn Research Center. <https://www.grc.nasa.gov/www/k-12/WindTunnel/Activities/Pascals_principle.html>. "As a result of this force, the piston on the right lifts a 10 pound weight a distance of 1 inch." Fetched 2026-12-15.

[^3]: 14.3 Pascal's Principle and Hydraulics, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/14-3-pascals-principle-and-hydraulics>. "A hydraulic jack is used to lift heavy loads, such as the ones used by auto mechanics to raise an automobile." Fetched 2026-12-15.
