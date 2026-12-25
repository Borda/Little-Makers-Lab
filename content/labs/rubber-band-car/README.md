# 🚗 Rubber band car

The 90–150 minute estimate assumes quick-drying glue. The guide suits ages 10–12. The child traces, cuts with strong scissors, glues, tapes and threads. An adult finishes the bottom of the notch, makes five holes and splits the skewer. The four small rear discs are pierced in pairs, so they need two of those holes. A younger friend can draw the driver and mark the destination.

## 🧪 First family trial

> [!IMPORTANT]
> Print the two sheets at the end of the standalone guide or in `rubber-band-car-template.pdf` single-sided on A4 at 100%. Measure both sides of each 5 cm square before cutting.

1. Cut out the shell from step 16 and draw the driver while the wheels dry.
2. Record the cardboard thickness and unstretched length of the rubber band. The [Czech test log](test.csv) is optional.
3. Check that the chassis rolls freely in step 12 before attaching the drive. The taped end of the band must clear the edges of the cutout throughout a full turn. Fit the shell after step 15.
4. Start with one turn on a clear, level floor. Try two only if resistance is low. Record three runs per setting on the trial page. Keep the same shell and measure from the front of the car at release. If it rolls back, record the furthest point and the stopping point separately.
5. After each run, check the direction of travel and the lines across the wheel centres and axles. If a wheel wobbles or the line shifts, stop and check the joint.

## 🏠 Family build

A family built the car from this guide at three times the printed size and it drove. At that size the joint between the wheels and the skewers was fragile. The repair page therefore tells a child who builds a larger car to reinforce the centre of every wheel before the first run. No distances were recorded, and the printed size has not been reported yet.

That build used four flat wheels. The wide rear wheels came later, so the lab no longer carries the prototype stamp. Restore it when somebody builds the current version.

## 🛞 Wide rear wheels

- **Why.** A flat wheel holds the skewer over 6 mm only and is easy to tilt. Each rear wheel now has two single discs C, Ø 4.5 cm, with their outer faces 3 cm apart. The two discs hold the skewer at two places, so the wheel should wobble less. The corrugated strip around them joins the discs and gives the wheel a tyre.
- **Strip.** Cut 16 × 3 cm with the ribs across, peel the paper off one side and wrap it ribs outwards. It adds about 2.5 mm all round, so the rear wheel ends at Ø 5 cm like the front one. The deck stays level and one turn still covers about 15.7 cm.
- **Front.** Two glued discs B, Ø 5 cm, stay on the 10 cm axle. The front wheels carry no drive.
- **Skewer.** The rear axle is 15 cm, the front one 10 cm and the pin 3 cm. Together with the cuts they need 29 cm. Two shorter skewers also work.
- **Cardboard.** The chassis, eight discs and two strips fit on 20 × 30 cm.
- **Open limits.** Peeling, the glue on the disc edges, the grip on the floor, slip on the axle and any change in travel need a physical trial.

## 📐 Artwork and geometry

- Edit the [cover](drawings/cover.svg), [tracing](drawings/trace-base.svg), [chassis cuts](drawings/cut-base.svg), [wheel gluing](drawings/glue-wheels.svg), [cut lengths](drawings/cut-lengths.svg), [wheel piercing](drawings/pierce-wheels.svg), [wheel spacing](drawings/wheel-spacing.svg), [rear discs](drawings/rear-discs.svg), [strip peeling](drawings/peel-strip.svg), [strip wrapping](drawings/wrap-tread.svg), [band loop](drawings/elastic-loop.svg), [shell fitting](drawings/fit-shell.svg) and [winding illustration](drawings/wheel-turns.svg) directly as SVGs.
- [Dimensions](dimensions.yaml) are in centimetres. The [drawing generator](scripts/car_parts.py) checks the fit of the parts and produces the cutting sheet and the assembly views that depend on measurements.
- When changing dimensions, update the authored SVGs, diagram labels, derived lengths, [Czech](langs/cs.yaml) and [English](langs/en.yaml) instructions and cutting sheet checks in [meta.yaml](meta.yaml). Shared diagrams give lengths below whole centimetres in millimetres, so both languages read them.

The [car model](scripts/rubber_band_car.py) uses the same dimensions for the glued front wheels, the wide rear wheels, skewers, sleeves and body. The original Linux renders used Blender 4.3.2.

## 🏁 Racing car body

The opening shows the finished car. Steps 16–18 add the shell once the drive works. Print the second sheet on light card. The bare chassis from steps 1–15 already runs. The two sides are 15 cm long. The strip follows seven edges measuring 15, 24, 29, 50, 29, 36 and 15 mm. The sloped windows each span 20 mm horizontally and rise 21 mm. Start with the 60 × 50 mm roof. Glue the tab faces inside the sides. Tape four outward feet to the deck, leaving 6 mm per side to the edge. Undo the tape to inspect the pin or to convert the chassis.

The [flat pattern](drawings/craft.svg) supplies the packed Blender texture. The generator combines it with the [finished view](drawings/cover.svg) for the print sheet and separates the same panels for the assembly steps. Leave the labelled SVG groups intact when editing.

- **16.** The child cuts out the centre strip and both sides with scissors and scores the folds. The sheet marks this 1.
- **17.** The sheet marks this 2. Green hatching marks the glue face of a folded roof tab. Press it against the inside of the side panel above the window. Repeat on the other side and work outwards from the roof.
- **18.** The sheet marks this 3. Fold the four feet outwards. When the drive is fitted, bridge each foot and the exposed cardboard between the wheels with tape.

## 🍼 Optional bottle body

Steps 19–21 offer a second body in place of the paper shell. The route uses the chassis and drive from steps 1–15 and needs no body sheet.

- **Build.** An empty, dry 0.5 l bottle stays screwed shut with its label peeled off. Two bottle caps stand open side up on the deck centre line, 6 cm and 9 cm from the rear edge, each held by a loop of tape. The bottle lies in the caps neck forwards with its base level with the rear edge. Above each cap, a strip of tape about 23 cm long passes over the bottle between the wheels. Both ends fold 2 cm under the long deck edges, so the tape never crosses the band under the deck centre.
- **Why caps.** A round body touches a straight straw at one point only, and the rear straws start 1.5 cm off the centre line, so the bottle cannot carry the axles itself. Lying flat on the deck, it would also press on the stop pin and cover the band where it winds. The caps lift it clear of both.
- **Can.** A clean food can with one end opened smooth is the second choice. An adult checks the rim and tapes it. The precaution is in the adult box, the safety note and step 19.
- **Pictures.** The adult symbol marks the can. The cap inset shows the open cap above a tape loop on the deck.
- **Comparison.** Measure three one-turn runs from the same line on the same track with the bottle and three without.

The [preparation](drawings/bottle-prepare.svg), [cap position](drawings/bottle-caps.svg) and [strap](drawings/bottle-belts.svg) drawings are editable SVGs. The bottle, can and cap sizes in [dimensions](dimensions.yaml) are design assumptions, not measured local products.

`make model rubber-band-car` seats both bodies in the caps, measures the bottle, can and cap meshes, and hides them from the cover render.

| Check                                              | Bottle Ø 6.5 × 20 cm | Can Ø 7.3 × 11 cm |
| -------------------------------------------------- | -------------------- | ----------------- |
| Depth in each cap (cm)                             | 0.367                | 0.322             |
| Body axis above the deck (cm)                      | 4.083                | 4.528             |
| Clearance over the taped pin (cm)                  | 0.502                | 0.547             |
| Clearance above the rear axle for the band (cm)    | 1.283                | 1.328             |
| Side clearance to each wheel (cm)                  | 1.992                | 1.867             |
| Strap length with 2 cm tucked under each edge (cm) | 23.1                 | 25.1              |

- The caps (Ø 3 cm, 1.2 cm tall) touch each other. They stay 0.5 cm in front of the notch and 0.597 cm from the taped pin.
- The 1.9 cm straps pass between the rear and front wheels, clear of the straw tape. Their tucked ends stop 1.846 cm to the side of the band, so the band winds without touching tape.
- The bottle neck overhangs the front edge by 4 cm. The 11 cm can ends before the pin.
- Open limits: physical fit, strap grip, any change in travel, and how the extra weight affects slip are untested. Bottle and cap shapes vary, so a footed or rounded base lines up less exactly with the rear edge.

## 🔧 Wheel diagnosis and repair

A line spanning the flush axle tip and the outer wheel face lets the child see if the two parts still move together. Inspect the joint with the band unwound. A slipping wheel with a round, intact hole can be refitted with one wrap of tape on the tip. Use a single 2 cm disc of light card on the inner face only when the centre hole has widened and the wheel is intact. The child makes a torn wheel or bent axle again with the same adult help as in the first build. Let the patch dry off the axle.

The nominal 0.06 cm patch leaves 0.34 cm to the straw at the front and 0.44 cm at the rear on a centred axle. At the rear it goes on the inner disc, and the wheel comes off the axle in one piece. Before the next powered run, check free rotation, clearance and wheel alignment. Use the same shell and starting line for three one-turn starts on the same track. Check steering and the joint marks after each run. Stop if anything rubs or loosens. The model confirms rigid fit. Patch adhesion and joint life need a physical trial.

## ✅ Validation to date

- `make model rubber-band-car` checks the finished meshes in Blender before saving. It measures the chassis and its cuts, the ends and radii of the axles, sleeves, wheel discs and stop pin, and the bores through the sleeves and discs. Each disc is drawn 0.003 cm thinner to show the seam between layers.
- The wheelbase is 12 cm. The centred side clearance is 0.4 cm per side at the front and 0.5 cm at the rear, and the radial clearance in the straw is 0.1 cm. One wheel turn without slip covers about 15.7 cm.
- The guide has eleven pages and two printable sheets. The build checks the 16 × 8 cm outline at least five 5 × 5 cm and four 4.5 × 4.5 cm bounding boxes on the first sheet, then a separate 5 × 5 cm calibration square on the second sheet.
- The model is static. The tape and rubber band are simplified. Print scale, friction, strength, slip, adhesion and travel distance still need physical testing.

## 💡 Inspiration

Science Buddies’ *Build a Rubber Band-Powered Car* inspired the split straw and drive cutout. [Sesame Workshop’s elastic band car](https://sesameworkshop.org/resources/make-an-elastic-band-energy-car/) also uses skewer axles in straws and wraps the band around the rear axle. The dimensions, illustrations and instructions were developed for this pilot.

## 🔬 Checked science

- Winding a rubber band stores energy in it, and letting go turns that energy into motion.[^1]
- The more turns you wind, the more energy is stored, so the car should go further (the card says this for two turns against one).[^2] A real rubber band is not a perfect spring, so the energy does not grow in exact proportion to the turns.
- The wheels push the floor back and the floor pushes the car forward, an equal and opposite pair of forces.[^3] The simplified model leaves out that the push comes from friction at the wheel edge and fails when the wheels slip.
- A rubber band can drive a model aeroplane's propeller as it unwinds.[^5]
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^4]

## 📝 Changelog

- **v6.0** — Give the car wide ribbed rear wheels that hold the axle at two places. Lengthen the rear axle to 15 cm, add a page on peeling and wrapping the strip, and set the time to 90–150 minutes. Withdraw the prototype stamp until the new wheels are built.
- **v5.0** — Add a simpler start and a link to *Paddle boat*. Set the suggested age to 10–12 instead of 7–12. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Record a family build at three times the size and advise reinforcing the wheels of a bigger car.
- **v4.0** — Add a removable car body, wheel joint reinforcement and repair checks, and a target for repeated runs.
- **v3.1** — Show how to reuse the single wheel pattern for all eight discs.
- **v3.0** — Build the car body from a plastic bottle on two upturned bottle caps, with three new step drawings, and update the materials, adult help, tips and checkpoints.
- Source the rubber-band propeller comparison.
- **v2.0** — Cite Carnegie Mellon and Sesame Workshop on elastic energy and car construction.
- **v2.0** — Add a one and a half turn challenge and reword the two-turn prediction and steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber band car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Rubber Band Car, spectrUM, University of Montana, p. 2. <https://www.umt.edu/spectrum/education/resources/resources-images/monte-booklets---rubber-band-car-enbridge-logo.pdf>. "This stores potential energy. When they twist back to return to their original, circular shape the energy is released as kinetic energy." Fetched 2026-12-20.

[^2]: The Car with a Lot of Potential, Polytechnic Institute of New York University via TeachEngineering, Procedure, step 3. <https://www.teachengineering.org/activities/view/nyu_carpotential_activity1>. "with a rubber band tightly twisted (elastic potential energy), the LEGO car can go farther" Fetched 2026-12-20.

[^3]: 4.4 Newton’s Third Law of Motion: Symmetry in Forces, College Physics 2e, OpenStax. <https://openstax.org/books/college-physics-2e/pages/4-4-newtons-third-law-of-motion-symmetry-in-forces>. "the first also experiences a force (equal in magnitude and opposite in direction)." Fetched 2026-12-20.

[^5]: Grade 8 Intermediate-Level Science Test, Spring 2009, New York State Education Department, p. 21. <https://www.nysedregents.org/grade8/science/Archive/609/2009exam.pdf>. "the rubber band unwinds and the propeller turns at a high speed, enabling the airplane to fly." Fetched 2026-12-20.

[^4]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
