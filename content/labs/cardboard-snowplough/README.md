# ❄️ Cardboard snowplough

Turn a toy truck into a snowplough with a side-turning blade and a street with a name of your own. The car follows a straight line while the blade changes the direction of the push on the snow. The [National Winter Service Research Group](https://anewwinterapproach.co.uk/wp-content/uploads/2020/03/NWSRG_Practical_Guide_for_Winter_Service_-_Treatments_for_Snow_and_Ice.pdf#page=6) describes adjusting blade angle to send snow to the roadside or along the road.

## 🧪 Family trial

Use a free-rolling toy car up to 5 cm wide with roughly 4 × 3 cm of flat bonnet and a bonnet 2–4 cm above the table. At those heights the 2 cm fold, which starts 0.4 cm above the bonnet, lies fully on the 5 cm blade raised by 2 mm. The [sheet](drawings/craft.svg) holds the 18 × 6 cm street, the 12 × 5 cm blade, the 9 × 3 cm arm, the 5 × 3 cm bracket, a house and a name plate. Glue the blade, arm and bracket on cardboard about 2 mm thick. Without a printer, draw the parts at the same sizes and rule lines B and C from the pin mark to the edges of the arm 2 cm behind it. The printed calibration square measures 50 × 50 mm in the exported PDF.

Lay the arm along the middle of the bonnet with the green line on its front edge, so 5 cm sticks out. Fold down the front 2 cm of the bracket and lay the bracket on top of the arm. An adult pierces both yellow dots 1 cm from the ends, inserts the split pin and covers its legs underneath with tape. The rounded front corners of the arm let the fold swing past. Stand the blade on a spare strip of cardboard while taping the bracket to the middle of its back, then pull the strip out. Stop and lift the blade slightly if it catches. Keep the pin and paper balls away from toddlers. [American Academy of Pediatrics](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx)

Tape both short ends of the street to an even table or floor. Three 1 cm paper balls lie on the printed circles, 7 cm from the start. Ask a friend to predict which side will collect the most snow. Start with the pin over the near end of the street and push slowly along the line until the pin reaches the far end. Count balls wholly beyond each long side, including zeros. Point the mark on the bracket at line A for a straight blade, B for the left end ahead and C for the right end ahead. Lock each setting with fresh masking tape across the joint. Put the balls back on their circles before every run.

Allow about 30 minutes for ages 7–12. A reused or borrowed toy and scrap card keep the estimated additional cost to a few crowns for paper, tape, glue and the split pin. Actual cost and family build time remain unmeasured. A child can choose the side of the street where the house stands and find the setting that keeps it clear.

## 📐 Model and proofs

The [Blender assembly](scripts/cardboard_snowplough.py) uses the [dimensions in centimetres](dimensions.yaml). The 9 cm donor truck has a 3.2 cm high bonnet, 4.6 cm tyre span and 2.1 cm wheels. Its 9 cm arm overlaps the bonnet by 4 cm. The bracket turns on a pin 4 cm ahead of the bonnet. The blade sits 2 mm above the street. The opening shows the truck at the start of a run with the blade in setting B.

| Setting | Blade angle (°) | Span across the road (cm) | Clearance from the nose (cm) | Distance to the balls (cm) | Fold to arm (cm) |
| ------- | --------------- | ------------------------: | ---------------------------: | -------------------------: | ---------------: |
| A       | 0               |                     12.00 |                         6.00 |                       4.30 |             0.80 |
| B       | +35             |                      9.91 |                         2.21 |                       1.27 |             0.51 |
| C       | −35             |                      9.91 |                         2.21 |                       1.27 |             0.51 |

`make model cardboard-snowplough` checked those three poses at the start of the run, the blade clearance above the street, the wheels' contact and clearance from the body, the swing of the fold past the arm and the snow spacing. The Czech standalone proofs hold four A4 pages: the card, two pages of building steps with troubleshooting and the sheet to cut out. The vector proof contains no bitmap images. Joint grip, clearing counts, physical print and family trials remain open.

## 🔬 Checked science

- A slanted plough blade moves the snow along the blade, so it leaves at the rear end of the blade.[^1] This is how a real plough throws snow to one side.[^2] The balls on the card are a simple model. Real snow is packed and heavy, and a real blade also lifts it.
- Small parts are a choking risk for children under 3, so the card keeps them away from toddlers.[^3]

## 📝 Changelog

- **v4.1** — Turn the arrow in the second fault picture the way the blade moved.
- **v4.0** — Add a simpler start and a link to *Glacier front*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add a printable street and houses, mark the blade settings and repeat runs from a fixed start.
- **v2.0** — Rename to Snow plough, add checked-science sources, and replace the badge challenge with a ball-tracing one.
- **v1.1** — Reuse shared 3D helpers for length checks and mesh measurements after modifiers.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cardboard snowplough* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Snow and Ice, City of Rockford, Illinois. <https://www.rockfordil.gov/365/Snow-Ice>. "As the plows move forward, snow moves along the blade from the left to the right." Fetched 2026-12-15.

[^2]: Why was snow piled up in my driveway by the snow plow?, Village of Rye Brook, New York. <https://ryebrookny.gov/question/why-was-snow-piled-up-in-my-driveway-by-the-snow-plow/>. "plow blades are angled to the right and discharge as a result to the right." Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
