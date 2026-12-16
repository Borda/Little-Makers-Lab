# 📦 Parcels in a delivery van

How should three differently shaped parcels go in a narrow van so each one can be delivered in order? Allow about 20 minutes for ages 6–12 with adult help. This test is about access in a single row. The chapter's bus activity instead counts how many passengers fit.

## 🧪 Family trial

Use an indoor table. Find an open box with about 17 × 7 cm of floor, such as a small packaging tray. An adult cuts away one short end, covers the cut edges with tape and puts the scissors away. Stop if a parcel jams or an edge comes loose. The [NHS baby and toddler safety guide](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) advises keeping scissors out of reach.

Choose light empty boxes or blocks of different heights and lengths. Test that they fit behind one another, with enough room to slide them out using their tops, and that two can never pass side by side. Keep the same three parcels and tray throughout. At each stop, slide out only the matching parcel through the opening, without lifting it or moving another. Stop counting at the first blocked delivery. In door-to-back order 1–2–3, all three can be delivered. Order 3–2–1 is blocked at the first stop, and 1–3–2 at the second. When loading through the same door, the final delivery goes in first.

The estimated extra cost is CZK 0–10 with reused packaging, a strip of tape and borrowed scissors and marker. No retail prices checked.

## 📐 Geometry

The [model](scripts/parcel_loading.py) uses the [dimensions](dimensions.yaml) to measure the 7 cm opening, confirm floor contact and check that each parcel fits through alone. Two cannot fit across the opening in their starting orientations. The longest parcel is 5 cm. The test only allows straight sliding in one row. The model checks clearance and the stated rules. Grip and handling need a physical family trial.

## 🔬 Checked science

- Scissors belong out of children's reach, so the adult cuts the box and puts the scissors away.[^1]
- Loading in reverse delivery order keeps the first shipment accessible. One documented procedure starts at the bulkhead with the last stop's order and works back towards the door in a rear-loading van.[^2]

## 📝 Changelog

- Source loading in reverse delivery order.
- **v1.1** — Add checked-science sources, a scissors-safety note and an extra loading reason sentence.
- **v1.0** — Introduce *Parcels in a delivery van* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep scissors, knives and razors out of children's reach." Fetched 2026-12-15.

[^2]: Ms S Brierley and others v Asda Stores Ltd, Employment Tribunal, United Kingdom, p. 32, paragraphs 81–82. <https://assets.publishing.service.gov.uk/media/69b2ad95c9de29c35c1258ec/Ms_S_Brierley___others_v_Asda_Stores_Ltd_-_2406372_08___others_-_judgment.pdf#page=32>. "the last delivery is loaded first, and the first delivery loaded last". Fetched 2026-12-16.
