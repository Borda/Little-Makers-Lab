# 📦 Parcels in a delivery van

How many of three numbered parcels can leave a narrow van in stop order, and how does the loading order change that? Allow about 20 minutes for ages 7–12. An adult cuts and tapes the door. The child draws the van, numbers the parcels, loads and tests. A younger helper can call the stops and take the parcels. This test is about access in a single row. The chapter's bus activity instead counts how many passengers fit.

## 🧪 Family trial

Use an indoor table. Find an open box with about 17 × 7 cm of floor, such as a small packaging tray. An adult cuts away one short end, covers the cut edges with tape and puts the scissors away. Stop if a parcel jams or an edge comes loose. The [NHS baby and toddler safety guide](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) advises keeping scissors out of reach.

The child draws two wheels and a window on one long side, with the window at the closed end. Choose light empty boxes or blocks of different heights, 4–6 cm wide and at most 5 cm long. Test that they fit behind one another, with enough room to slide them out using their tops, and that two can never pass side by side. Keep the same three parcels and tray throughout. At each stop, slide out only the matching parcel through the opening, without lifting it or moving another. Hold the van with the other hand. Stop counting at the first blocked delivery and unload the rest before the next load. The table gives the order in which parcels go in, and the first one goes right to the back. Loading 1, 2, 3 delivers none, 2, 3, 1 delivers one and 3, 2, 1 delivers all three. Across all six loads the count is never two, because once two have left in order the third has a free way out. The opening picture shows the parcels waiting beside the van, so it does not reveal the result.

Troubleshooting covers narrow parcels that stand side by side and a row that is too long for the van.

The estimated extra cost is CZK 0–10 with reused packaging, a strip of tape and borrowed scissors and marker. No retail prices checked.

## 📐 Geometry

The [model](scripts/parcel_loading.py) uses the [dimensions](dimensions.yaml) to measure the 7 cm opening, confirm floor contact and check that each parcel fits through alone. Two cannot fit across the opening in their starting orientations. The longest parcel is 5 cm and the row of three leaves 3.72 cm of spare length. The model counts the deliveries for all six loading orders. It then stands the parcels outside for the picture and adds the drawn wheels and window. The test only allows straight sliding in one row. The model checks clearance and the stated rules. Grip and handling need a physical family trial.

## 🔬 Checked science

- Loading in reverse delivery order keeps the first shipment accessible. One documented procedure starts at the bulkhead with the last stop's order and works back towards the door in a rear-loading van.[^2]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Tipper lorry*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.1** — Mark the loading order and check that parcels fit in a single row.
- **v2.0** — Add family play and discovery tasks to *Parcels in a delivery van* and revise the trial instructions.
- Drop the cutting and craft supervision sources, with the claims they backed under checked science.
- Source loading in reverse delivery order.
- **v1.1** — Add checked-science sources, a scissors-safety note and an extra loading reason sentence.
- **v1.0** — Introduce *Parcels in a delivery van* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Ms S Brierley and others v Asda Stores Ltd, Employment Tribunal, United Kingdom, p. 32, paragraphs 81–82. <https://assets.publishing.service.gov.uk/media/69b2ad95c9de29c35c1258ec/Ms_S_Brierley___others_v_Asda_Stores_Ltd_-_2406372_08___others_-_judgment.pdf#page=32>. "the last delivery is loaded first, and the first delivery loaded last". Fetched 2026-12-16.
