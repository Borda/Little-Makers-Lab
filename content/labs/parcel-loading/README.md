# 📦 Parcels in a delivery van

How many of three numbered parcels can leave a narrow van in stop order, and how does the loading order change that? Allow about 20–45 minutes for ages 7–12. An adult cuts the door. The child tapes the edges, adds a cab and four cap wheels, numbers the parcels, loads and tests. For a simpler start leave out the cab and the wheels. The test works the same in the bare box, and a younger helper can call the stops. This test is about access in a single row. The chapter's bus activity instead counts how many passengers fit.

## 🧪 Family trial

Use an indoor table. Find an open box with about 17 × 7 cm of floor and 3 cm walls, such as a small packaging tray. An adult cuts away the left short wall. The child folds three strips of tape over the cut edges. The adult puts the scissors away after the build and keeps the bottle caps away from small children. Stop if a parcel jams or an edge comes loose. The [NHS baby and toddler safety guide](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) advises keeping scissors out of reach.

A closed box of about 4 × 7 × 6 cm becomes the cab. Two strips of double-sided tape hold it against the outside of the right wall. Ordinary tape crosses the joint on both sides. Four bottle caps go on with the flat side to the wall, one near the door and one on the cab at each side. They stand on the table like the van, so they carry no weight, do not turn and leave the base flat. The windows and lights are drawn.

Choose light empty boxes or blocks of different heights, 4–6 cm wide and at most 5 cm long. Test that they fit behind one another, with enough room to slide them out using their tops, and that two can never pass side by side. Keep the same three parcels and tray throughout. At each stop, slide out only the matching parcel through the opening, without lifting it or moving another. Hold the cab with the other hand. Stop counting at the first blocked delivery and unload the rest before the next load. The table gives the order in which parcels go in, and the first one goes right up to the cab. Loading 1, 2, 3 delivers none, 2, 3, 1 delivers one and 3, 2, 1 delivers all three. Across all six loads the count is never two, because once two have left in order the third has a free way out. The opening picture shows the parcels waiting beside the van, so it does not reveal the result.

Troubleshooting covers narrow parcels that stand side by side and a row that is too long for the van.

The step estimates are 2 minutes for the adult’s cut, 3 for the edges, 5 for the cab, 6 for the wheels and windows, 5 for finding and numbering the parcels, 2 for the trial row and 10 for the three loads. That makes 33 minutes, with the adult busy for about 2 of them. Nobody has timed the build.

The estimated extra cost is CZK 0–50 with reused packaging and caps, tape, double-sided tape and borrowed scissors, ruler and markers. No retail prices checked.

## 📐 Geometry

The [model](scripts/parcel_loading.py) uses the [dimensions](dimensions.yaml) to measure the 7 cm opening, confirm floor contact and check that each parcel fits through alone. Two cannot fit across the opening in their starting orientations. The longest parcel is 5 cm and the row of three leaves 3.72 cm of spare length. The model counts the deliveries for all six loading orders. The top of the lowest parcel lies 0.82 cm under the rim, so fingers reach it. The cab stands on the table outside the bay, rises 3 cm above the walls and leaves the cargo space unchanged. The whole van is 21.1 cm long. The four 3 cm caps touch the table, clear the door tape and have their tape squares wholly on a wall. The model then stands the parcels outside for the picture. The test only allows straight sliding in one row. The model checks clearance and the stated rules. Grip, handling and the strength of the taped cab and caps need a physical family trial. Nobody has built this version yet.

## 🔬 Checked science

- Loading in reverse delivery order keeps the first shipment accessible. One documented procedure starts at the bulkhead with the last stop's order and works back towards the door in a rear-loading van.[^2]

## 📝 Changelog

- **v4.0** — Rebuild *Parcels in a delivery van* with a cab box and four bottle cap wheels. Let the child tape the door edges. Say "up to the cab" instead of "to the back". Add a ruler to the tools and an eighth picture step. Offer the bare box as the simpler start. Redraw the illustrations and set the time to 20–45 minutes.
- **v3.0** — Add a simpler start and a link to *Tipper lorry*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.1** — Mark the loading order and check that parcels fit in a single row.
- **v2.0** — Add family play and discovery tasks to *Parcels in a delivery van* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- Source loading in reverse delivery order.
- **v1.1** — Add checked-science sources, a scissors-safety note and an extra loading reason sentence.
- **v1.0** — Introduce *Parcels in a delivery van* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Ms S Brierley and others v Asda Stores Ltd, Employment Tribunal, United Kingdom, p. 32, paragraphs 81–82. <https://assets.publishing.service.gov.uk/media/69b2ad95c9de29c35c1258ec/Ms_S_Brierley___others_v_Asda_Stores_Ltd_-_2406372_08___others_-_judgment.pdf#page=32>. "the last delivery is loaded first, and the first delivery loaded last". Fetched 2026-12-16.
