# 🌊 A river in a baking tray

Where does sand wash away at the first bend? The child scratches a pencil furrow 1 cm behind the outer bank A and the inner bank B, then measures the gap from each furrow to the channel after three equal pours. A gap that shrinks shows lost sand. Each pour starts where the previous one left off. This tracks change over time in one channel. It cannot tell us whether three freshly built channels would behave alike.

## 🧪 Family trial

Use a level indoor table and a cool, deep baking tray or plastic tub. The child builds, pours 50 ml from a small cup and measures. An adult stays beside the child during pouring. Stop and dry spills immediately. Empty the tray after the activity, keeping sand out of the drain. Wash hands together.

1. Pack about 1,100 ml of clean, damp play sand into 20 cm of the tray. Damp sand keeps its shape when squeezed. Shape the slope from 4 cm high at the wall to 2 cm high at the outlet. Leave the other 10 cm clear to catch water.
2. Trace the winding channel with a finger, deepen it and open its low end. Scratch a furrow 1 cm behind each bank at the first bend. Measure both gaps and note them on paper. Predict which bank will lose sand.
3. Pour 50 ml from low above the high end while counting to five. Wait for the water to run away. Measure both gaps in millimetres and compare them with the gaps before the pour. Record fresh loss at A, B, both banks or neither. Darker wet sand alone does not count. Leave the channel alone and repeat twice with the same cup, position, height and pace.

Pour three times at most, because a fourth pour would back up into the outlet. The challenge for ages 10–12 looks at the second bend, which turns the other way. The child adds furrows there before the first pour, so it needs no extra water. A failed pour counts as one of the three. The tabletop stream can soak in, cut across a bend or move both banks. Record what happens even when it differs from a natural river. The [drawing of the banks](drawings/banks.svg) shows the change found in real streams, not a measured result from the tray.

Allow about 35 minutes for ages 7–12. This is an estimate of 20 minutes for the build and 15 for three rounds of guessing, pouring and measuring. With play sand on hand and a borrowed tray, measuring cup, pencil and ruler, estimated extra spending is under CZK 5 for tap water. No purchase prices or family timings have been recorded.

## 📐 Geometry

The [model](scripts/river_model.py) uses the [tray and channel dimensions](dimensions.yaml). Running `make model river-model` checked a 30 × 18 cm floor, a 5 cm rim and a 20 cm slope. The bed descends from 3 to 1 cm above the floor. The two bends reach 3 cm either side of the centre line. The channel is 2 cm across and 1 cm deep in each transverse section. The slope holds about 1.05 litres of packed sand after carving. The furrows run 3 cm along the first bend, 1 cm from the edges of the channel, and fit inside the tray.

The open end measures 10 × 18 cm. If all the water collects there with no sand moving into the basin, the depths after 50, 100 and 150 ml are 0.278, 0.556 and 0.833 cm. All three are below the 1 cm outlet. The blue strip shows the route through the starting channel. Flow, bank stability, print and family trials remain unverified.

## 💡 Sources

- The [National Park Service guide to meandering streams](https://www.nps.gov/articles/meandering-stream.htm) explains how faster flow near the outer bank can remove sediment and slower flow inside can leave sand behind. The card adapts this observation to a single tabletop bend.
- [Early Learning Victoria’s water safety policy](https://earlylearning.vic.gov.au/water-safety-policy) informs the adult staying beside the child and emptying the tray after play. The [Northern Ireland Department of Education](https://www.education-ni.gov.uk/articles/frequently-asked-questions-education-restart) recommends washing hands after sand play.

## 🔬 Checked science

- The water on the outside of a bend moves faster and wears that bank away, so outer bank A loses sand.[^1] The page describes real stream bends, so the tray is a small model of the same effect.
- The slower current on the inside of a bend drops its sand, so inner bank B gains it.[^2] The page names coarse sediment, especially sand, which matches the play sand in the tray.
- A real stream moves sideways by eroding the outer bank and building up the inner bank, without getting wider.[^3] This is why a bend keeps its shape and slowly shifts.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Slope erosion*. Set the time to 35 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *A river in a baking tray* and revise the trial instructions.
- **v1.1** — Reword the reason on bank erosion, drop the Victoria link, and add checked-science sources on bends.
- **v1.0** — Introduce *A river in a baking tray* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "the outer edge of water is moving faster than the inner. This creates an erosional surface on the outer edge." Fetched 2026-12-15.

[^2]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "the reduced current at the inside of the meander results in the deposition of coarse sediment, especially sand." Fetched 2026-12-15.

[^3]: Fluvial Features—Meandering Stream, National Park Service. <https://www.nps.gov/articles/meandering-stream.htm>. "by eroding its outer bank and depositing material along its inner bank, a stream moves sideways without changing its width." Fetched 2026-12-15.
