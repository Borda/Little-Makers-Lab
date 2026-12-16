# 🚗 Rubber band car

The 60–90 minute estimate assumes quick-drying glue.

## 🧪 First family trial

> [!IMPORTANT]
> Print page 9 of the standalone guide or the first page of `rubber-band-car-template.pdf` single-sided on A4 at 100%. Measure the square in both directions before cutting. Each side should be 5 cm.

1. Keep pages 1–8 for reference.
2. Record the cardboard thickness and unstretched length of the rubber band. The [Czech test log](test.csv) is optional.
3. Check that the car rolls freely in step 9 before attaching the drive. If the wheels wobble, check the centre holes and wheel alignment. The taped end of the band must clear the edges of the cutout throughout a full turn.
4. Start with one turn on a clear, level floor. Try two only if resistance is low. Record three runs per setting on page 7. Measure from the front of the car at release. If it rolls back, record the furthest point and the stopping point separately.

## 📐 Artwork and geometry

- Edit the [cover](drawings/cover.svg), [cut lengths](drawings/cut-lengths.svg), [wheel spacing](drawings/wheel-spacing.svg), [band loop](drawings/elastic-loop.svg) and [winding illustration](drawings/wheel-turns.svg) directly as SVGs.
- [Dimensions](dimensions.yaml) are in centimetres. The [drawing generator](scripts/car_parts.py) checks the fit of the parts and produces the chassis, wheel pair, cutting sheet and eight assembly views.
- When changing dimensions, update the authored SVGs, diagram labels, derived lengths, [Czech](langs/cs.yaml) and [English](langs/en.yaml) instructions and cutting sheet checks in [meta.yaml](meta.yaml). Shared diagrams use decimal commas in both languages.

The [car model](scripts/rubber_band_car.py) uses the same dimensions for the laminated wheels, skewers, sleeves and body. The original Linux renders used Blender 4.3.2.

## 🏁 Optional racing body

The opening shows the finished car. For the basic test skip page 6. To dress the chassis, follow steps 13–15 on page 6 and print page 10 (the second template sheet) on light card. The two sides are 15 cm long. The strip follows seven edges measuring 15, 24, 29, 50, 29, 36 and 15 mm. The sloped windows each span 20 mm horizontally and rise 21 mm. Start with the 60 × 50 mm roof. Glue the tab faces inside the sides. Tape four outward feet to the deck, leaving 6 mm per side to the edge. Undo the tape to inspect the pin or to convert the chassis. Compare one turn with and without the body on the same floor.

The [flat pattern](drawings/craft.svg) supplies the packed Blender texture. The generator combines it with the [finished view](drawings/cover.svg) for the print sheet and separates the same panels for the assembly steps. Leave the labelled SVG groups intact when editing.

## ✅ Validation to date

- `make model rubber-band-car` checks the finished meshes in Blender before saving. It measures the chassis and its cuts, the ends and radii of the axles, sleeves, wheel discs and stop pin, and the bores through the sleeves and discs. Each disc is drawn 0.003 cm thinner to show the seam between layers.
- The wheelbase is 12 cm. The centred side clearance is 0.4 cm per side and the radial clearance in the straw is 0.1 cm. One wheel turn without slip covers about 15.7 cm.
- The guide has eight instruction pages and two printable sheets. The build checks the 16 × 8 cm outline and at least nine 5 × 5 cm bounding boxes on page 9, then a separate 5 × 5 cm calibration square on page 10.
- The model is static. The tape and rubber band are simplified. Print scale, friction, strength, slip, adhesion and travel distance still need physical testing.

## 💡 Inspiration

Science Buddies’ *Build a Rubber Band-Powered Car* inspired the split straw and drive cutout. [Sesame Workshop’s elastic band car](https://sesameworkshop.org/resources/make-an-elastic-band-energy-car/) also uses skewer axles in straws and wraps the band around the rear axle. The dimensions, illustrations and instructions were developed for this pilot.

## 🔬 Checked science

- Winding a rubber band stores energy in it, and letting go turns that energy into motion.[^1]
- The more turns you wind, the more energy is stored, so the car should go further (the card says this for two turns against one).[^2] A real rubber band is not a perfect spring, so the energy does not grow in exact proportion to the turns.
- The wheels push the floor back and the floor pushes the car forward, an equal and opposite pair of forces.[^3] The simplified model leaves out that the push comes from friction at the wheel edge and fails when the wheels slip.
- A rubber band can drive a model aeroplane's propeller as it unwinds. The course model uses the band to turn a wire hooked to the propeller.[^5]
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^4]

## 📝 Changelog

- Source the rubber-band propeller comparison.
- **v2.0** — Cite Carnegie Mellon and Sesame Workshop on elastic energy and car construction.
- **v2.0** — Add a one and a half turn challenge and reword the two-turn prediction and steps.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber band car* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Rubber Band Dragster, Carnegie Mellon University student design. <https://www.cs.cmu.edu/~rapidproto/students.06/aseibert/project1/concept2_aseibert.html>. "it will spin the rear axle and move the car." Fetched 2026-12-15.

[^2]: Propeller-driven Vehicles, Southern Methodist University. <https://s2.smu.edu/propulsion/Pages/proplab.htm>. "The more times you wind the propeller, the more energy you store and therefore, the further the car should go." Fetched 2026-12-15.

[^3]: Newton's Laws of Motion, NASA Glenn Research Center. <https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/>. "Whenever one object exerts a force on a second object, the second object exerts an equal and opposite force on the first." Fetched 2026-12-15.

[^5]: Airplane with Launcher, Ruixin Li, course 15-294 project gallery, Carnegie Mellon University. <https://www.cs.cmu.edu/afs/cs/academic/class/15294-s15/gallery3/ruixinl/>. "when the rubber band causes the wire to rotate, the hook causes the propeller blade to spin." Fetched 2026-12-16.

[^4]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
