# 🚌 How many bus trips?

How many trips will move twelve passengers from A to B if the same bus can use two, four or six seats? Grouping the same passengers shows how capacity changes the number of journeys. Allow an estimated 45 minutes for ages 7–12, including the time for the glue to dry. An adult only cuts out the parts.

## 🧪 Family trial

Use a clear indoor table. Print the [sheet](drawings/craft.svg) at 100%. An adult trims the blank edges so that the pattern fits thin card of at least 22 × 18 cm. The child glues it on. Once it is dry, an adult cuts along the solid lines, snips one short line at each corner and puts the scissors away. The child scores the dashes with a pencil and ruler, folds the walls with the pictures outside and glues the striped tabs behind the ends. The open top leaves all six places easy to load.

Lay six tiles on the floor by the windows, trace them as seats and take them out. Draw a face on each of the twelve passengers. Keep the bus, stops and passengers the same. Predict the number of trips to B for each number of seats. Seat two passengers, slide the bus to B, unload and make one mark in the table. Go back empty without a mark. Stop when all twelve are at B and count the marks. Return everyone to A and repeat with four and then six passengers per trip.

Each trip takes one full group in the main trials. Dividing twelve by the seats in use gives six, three and two trips. The step from two to four seats saves three trips and the step from four to six saves only one. In the last challenge one seat needs twelve trips and three seats need four, all full. Five seats need three trips and leave three seats empty on the last one.

If a passenger slips out of place, pause and put it back on its seat. Stop if a piece goes missing. The [NHS guide to baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) advises keeping scissors and small objects out of reach. Count the fourteen tiles before putting them away.

Estimated extra cost is CZK 0 with thin cereal-box card and household glue, pencils, ruler and scissors. Borrow the tools if necessary. No retail prices were checked.

## 📐 Geometry

The [model](scripts/bus_capacity.py) checks that the [dimensions](dimensions.yaml) fit the 17 × 21.5 cm sheet. The 21 × 11.4 cm net leaves 0.6 cm beside two columns of seven 2.5 × 2.5 cm tiles. The net fills the length of the sheet. The calibration square lies on the underside of the floor, so the parts can use the whole page. The net folds to a floor of 16 × 6.4 cm with walls of 2.5 cm. With one to six seats in use, the tiles rest on the floor 0.055 cm above the table and keep at least 0.65 cm from the walls. The opening shows the first two-seat trip with ten people waiting, so it does not reveal a trip count.

The trip counts follow from the rules. A family trial still needs to check glue strength, folding of the glued sheet, sliding behaviour and the time estimate.

## 🔬 Checked science

- The trip count is arithmetic, not a fact about nature: 12 passengers take 6 trips with 2 seats, 3 trips with 4 seats and 2 trips with 6 seats, and a last trip carries any rest. No source is needed.
- Small parts are a choking risk for children under 3, so the card keeps the tiles away from toddlers.[^1]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Parcels in a delivery van*. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.1** — Let the child order the passengers and mark the stops before boarding.
- **v2.0** — Add family play and discovery tasks to *How many bus trips?* and revise the trial heading.
- **v1.1** — Add checked-science sources for the small-parts choking warning.
- **v1.0** — Introduce *How many bus trips?* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." Fetched 2026-12-15.
