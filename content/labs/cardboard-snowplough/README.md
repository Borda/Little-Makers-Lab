# ❄️ Cardboard snowplough

Turn a toy truck into a snowplough with a side-turning blade and a badge of your own. The car follows a straight line while the blade changes the direction of the push on the snow. The [National Winter Service Research Group](https://anewwinterapproach.co.uk/wp-content/uploads/2020/03/NWSRG_Practical_Guide_for_Winter_Service_-_Treatments_for_Snow_and_Ice.pdf#page=6) describes adjusting blade angle to send snow to the roadside or along the road.

## 🧪 Family trial

Use a free-rolling toy car up to 5 cm wide with roughly 4 × 3 cm of flat bonnet and at least 2 cm of bonnet height. On an even indoor table or floor, centre the 9 × 3 cm stiff arm on the bonnet with 5 cm in front. Fold the 4 × 3 cm tab across its midpoint. An adult pierces both pieces about 6 mm from their overlapping tips, inserts the split pin and covers its legs underneath with tape. Tape the upright tab to the middle of the back of the 12 × 5 cm blade. Rest the wheels on the surface while setting the blade a hair above it. Check the car rolls freely in each position. Stop and lift the blade slightly if it catches. Collect the paper balls after each demonstration and keep loose small items away from toddlers. [American Academy of Pediatrics](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx)

Draw the 18 × 6 cm road on a sheet of A3 or two sheets of A4 joined along a long edge. Leave 16 cm of paper behind the start for the full car. The modelled truck and pivot need 13.4 cm. Check both endpoints before trying a different vehicle. Put three 1 cm paper balls across the middle and mark their positions. Ask a friend to predict which side will collect the most snow. Centre the blade pivot over the start line and push the toy slowly along the centre line until the pivot reaches the far end. Count balls wholly beyond each long side, including zeros. Reset the balls and repeat with the left end leading and the right end leading at matching angles. Trace the rear edge of the tab on the arm for each of the three positions. Use fresh masking tape across the joint each time to hold the chosen setting. Keep the decorated plough for play and roll up the road between trials.

Allow about 30 minutes for ages 7–12. A reused or borrowed toy and scrap card keep the estimated additional cost to a few crowns for paper, tape and the split pin. Actual cost and family build time remain unmeasured.

The optional [street pattern and house cards](drawings/craft.svg) let the child choose a pavement to protect. Trace the 60 × 180 mm rectangle, remove the pattern and copy the centre line and three 10 mm circles with centres 18 mm apart. Put the house cards outside the sheet to leave the blade free. Draw residents in the windows and ask which setting would keep their side clear. Reset the balls and repeat with the same run before giving the other house a turn. The printed calibration square measures 50 × 50 mm in the exported PDF.

## 📐 Model and proofs

The [Blender assembly](scripts/cardboard_snowplough.py) uses the [dimensions in centimetres](dimensions.yaml). The 9 cm donor truck has a 3.2 cm high bonnet, 4.6 cm tyre span and 2.1 cm wheels. Its 9 cm arm overlaps the bonnet by 4 cm. The folded tab pivots 4.4 cm ahead of the bonnet. The blade sits 1 mm above the paper road. The illustrated opening shows the trial on light floorboards with the car approaching the snow row.

| Blade angle (°) | Span across the road (cm) | Clearance from the nose (cm) |
| --------------- | ------------------------: | ---------------------------: |
| 0               |                     12.00 |                         5.80 |
| −35             |                      9.94 |                         2.12 |
| +35             |                      9.94 |                         2.12 |

`make model cardboard-snowplough` checked those three poses, the blade clearance above the paper, the wheels' contact and clearance from the body, the snow spacing, and the endpoints on the test sheet. Both Czech standalone proofs include three A4 pages. The illustrated proof at `build/labs/cs/cardboard-snowplough.pdf` embeds the opening render. The vector proof at `build/labs/vector/cs/cardboard-snowplough.pdf` contains no bitmap images. Both were inspected for fitting, contrast and the assembly sequence. Joint grip, clearing counts, physical print and family trials remain open.

## 🔬 Checked science

- A slanted plough blade moves the snow along the blade, so it leaves at the rear end of the blade.[^1] This is how a real plough throws snow to one side.[^2] The balls on the card are a simple model. Real snow is packed and heavy, and a real blade also lifts it.
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^3]

## 📝 Changelog

- **v3.0** — Add a printable street and houses, mark the blade settings and repeat runs from a fixed start.
- **v2.0** — Rename to Snow plough, add checked-science sources, and replace the badge challenge with a ball-tracing one.
- **v1.1** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard snowplough* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Snow and Ice, City of Rockford, Illinois. <https://www.rockfordil.gov/365/Snow-Ice>. "As the plows move forward, snow moves along the blade from the left to the right." Fetched 2026-12-15.

[^2]: Why was snow piled up in my driveway by the snow plow?, Village of Rye Brook, New York. <https://ryebrookny.gov/question/why-was-snow-piled-up-in-my-driveway-by-the-snow-plow/>. "plow blades are angled to the right and discharge as a result to the right." Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
