# 🌊 A river in a baking tray

Where does sand wash away at the first bend? The child watches the outside bank A and the inside bank B during three equal pours. Each pour starts where the previous one left off. This tracks change over time in one channel. It cannot tell us whether three freshly built channels would behave alike.

## 🧪 Family trial

Use a level indoor table and a cool, deep baking tray or plastic tub. An adult should stay beside the child and help pour. Stop and dry spills immediately. Empty the tray after the activity, keeping sand out of the drain. Wash hands together.

1. Pack about 1.1 litres of clean, damp play sand into the left 20 cm of the tray. Shape the slope from 4 cm high at the left wall to 2 cm high at the outlet. Leave the rightmost 10 cm clear to catch water.
2. Trace the winding channel with a finger. Compare the banks at the first bend with the [drawing](drawings/banks.svg). Predict which edge will retreat.
3. Pour 50 ml in five seconds from just above the upstream end. Record fresh loss at A, B, both banks or neither. Darker wet sand alone does not count. Leave the channel alone and repeat twice with the same cup, position, height and pace. Compare the three observations with the predictions.

For the slower pour challenge, rebuild with similarly damp sand and keep the original dimensions and water quantity. Compare the first pours on the two fresh slopes. The tabletop stream can soak in, cut across a bend or move both banks. Record what happens even when it differs from a natural river.

Allow about 25 minutes for ages 7–12. With play sand on hand and a borrowed tray, measuring cup, pencil and ruler, estimated extra spending is under CZK 5 for tap water. No purchase prices or family timings have been recorded.

## 📐 Geometry

The [model](scripts/river_model.py) uses the [tray and channel dimensions](dimensions.yaml). Running `make model river-model` checked a 30 × 18 cm floor, a 5 cm rim and a 20 cm slope. The bed descends from 3 to 1 cm above the floor. The two bends reach 3 cm either side of the centre line. The channel is 2 cm across and 1 cm deep in each transverse section. The slope holds about 1.05 litres of packed sand after carving.

The open end measures 10 × 18 cm. If all the water collects there with no sand moving into the basin, the depths after 50, 100 and 150 ml are 0.278, 0.556 and 0.833 cm. All three are below the 1 cm outlet. The blue strip shows the route through the starting channel. Flow, bank stability, print and family trials remain unverified.

## 💡 Sources

- The [National Park Service guide to meandering streams](https://www.nps.gov/articles/meandering-stream.htm) explains how faster flow near the outer bank can remove sediment and slower flow inside can leave sand behind. The card adapts this observation to a single tabletop bend.
- [Early Learning Victoria’s water safety policy](https://earlylearning.vic.gov.au/water-safety-policy) informs close adult supervision and emptying the tray after play. The [Northern Ireland Department of Education](https://www.education-ni.gov.uk/articles/frequently-asked-questions-education-restart) recommends washing hands after sand play.

## 🔬 Checked science

- The water on the outside of a bend moves faster and wears that bank away, so outer bank A loses sand.[^1] The page describes real stream bends, so the tray is a small model of the same effect.
- The slower current on the inside of a bend drops its sand, so inner bank B gains it.[^2] The page names coarse sediment, especially sand, which matches the play sand in the tray.
- A real stream moves sideways by eroding the outer bank and building up the inner bank, without getting wider.[^3] This is why a bend keeps its shape and slowly shifts.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *A river in a baking tray* and revise the trial instructions.
- **v1.1** — Reword the reason on bank erosion, drop the Victoria link, and add checked-science sources on bends.
- **v1.0** — Introduce *A river in a baking tray* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "the outer edge of water is moving faster than the inner. This creates an erosional surface on the outer edge." Fetched 2026-12-15.

[^2]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "the reduced current at the inside of the meander results in the deposition of coarse sediment, especially sand." Fetched 2026-12-15.

[^3]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "by eroding its outer bank and depositing material along its inner bank, a stream moves sideways without changing its width." Fetched 2026-12-15.
