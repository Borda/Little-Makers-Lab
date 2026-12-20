# 🚗 Rubber band car

The 60–90 minute estimate assumes quick-drying glue.

## 🧪 First family trial

> [!IMPORTANT]
> Print page 10 of the standalone guide or the first page of `rubber-band-car-template.pdf` single-sided on A4 at 100%. Measure the square in both directions before cutting. Each side should be 5 cm.

1. Keep pages 1–9 for reference.
2. Record the cardboard thickness and unstretched length of the rubber band. The [Czech test log](test.csv) is optional.
3. Check that the car rolls freely in step 9 before attaching the drive. If the wheels wobble, check the centre holes and wheel alignment. The taped end of the band must clear the edges of the cutout throughout a full turn.
4. Start with one turn on a clear, level floor. Try two only if resistance is low. Record three runs per setting on page 8. Measure from the front of the car at release. If it rolls back, record the furthest point and the stopping point separately.

## 📐 Artwork and geometry

- Edit the [cover](drawings/cover.svg), [cut lengths](drawings/cut-lengths.svg), [wheel spacing](drawings/wheel-spacing.svg), [band loop](drawings/elastic-loop.svg) and [winding illustration](drawings/wheel-turns.svg) directly as SVGs.
- [Dimensions](dimensions.yaml) are in centimetres. The [drawing generator](scripts/car_parts.py) checks the fit of the parts and produces the chassis, wheel pair, cutting sheet and eight assembly views.
- When changing dimensions, update the authored SVGs, diagram labels, derived lengths, [Czech](langs/cs.yaml) and [English](langs/en.yaml) instructions and cutting sheet checks in [meta.yaml](meta.yaml). Shared diagrams use decimal commas in both languages.

The [car model](scripts/rubber_band_car.py) uses the same dimensions for the laminated wheels, skewers, sleeves and body. The original Linux renders used Blender 4.3.2.

## 🏁 Optional racing body

The opening shows the finished car. For the basic test skip pages 6 and 7. To dress the chassis, follow steps 13–15 on page 6 and print page 11 (the second template sheet) on light card. The two sides are 15 cm long. The strip follows seven edges measuring 15, 24, 29, 50, 29, 36 and 15 mm. The sloped windows each span 20 mm horizontally and rise 21 mm. Start with the 60 × 50 mm roof. Glue the tab faces inside the sides. Tape four outward feet to the deck, leaving 6 mm per side to the edge. Undo the tape to inspect the pin or to convert the chassis. Compare one turn with and without the body on the same floor.

The [flat pattern](drawings/craft.svg) supplies the packed Blender texture. The generator combines it with the [finished view](drawings/cover.svg) for the print sheet and separates the same panels for the assembly steps. Leave the labelled SVG groups intact when editing.

- **13.** An adult cuts out the centre strip and both sides.
- **14.** Green hatching marks the glue face of a folded roof tab. Press it against the inside of the side panel above the window. Repeat on the other side and work outwards from the roof.
- **15.** Fold the four feet outwards. The yellow tape bridges each foot and the exposed cardboard between the wheels.

## 🍼 Optional bottle body

Page 7 (steps 16–18) offers a second body instead of the paper shell. It uses no printed sheet. The finished corrugated chassis, wheels, straws, band and pin stay as built, so steps 1–12 and the trial are unchanged.

- **Build.** An empty, dry 0.5 l bottle stays screwed shut with its label peeled off. Two bottle caps stand open side up on the deck centre line, 6 cm and 9 cm from the rear edge, each held by a loop of tape. The bottle lies in the caps neck forwards with its base level with the rear edge. Above each cap, a strip of tape about 23 cm long passes over the bottle between the wheels. Both ends fold 2 cm under the long deck edges, so the tape never crosses the band under the deck centre.
- **Why caps.** A round body touches a straight straw at one point only, and the rear straws start 1.5 cm off the centre line, so the bottle cannot carry the axles itself. Lying flat on the deck, it would also press on the stop pin and cover the band where it winds. The caps lift it clear of both.
- **Can.** A clean food can with one end opened smooth is the second choice. An adult checks the rim and tapes it. The precaution is in the adult box, the safety note and step 16.
- **Pictures.** The adult symbol marks the paper cutout and the can. The cap inset shows the open cap above a tape loop on the deck.
- **Comparison.** Measure three one-turn runs from the same line on the same track with the bottle and three without. The challenges are unchanged.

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

## ✅ Validation to date

- `make model rubber-band-car` checks the finished meshes in Blender before saving. It measures the chassis and its cuts, the ends and radii of the axles, sleeves, wheel discs and stop pin, and the bores through the sleeves and discs. Each disc is drawn 0.003 cm thinner to show the seam between layers.
- The wheelbase is 12 cm. The centred side clearance is 0.4 cm per side and the radial clearance in the straw is 0.1 cm. One wheel turn without slip covers about 15.7 cm.
- The guide has nine instruction pages and two printable sheets. The build checks the 16 × 8 cm outline and at least nine 5 × 5 cm bounding boxes on page 10, then a separate 5 × 5 cm calibration square on page 11.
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
