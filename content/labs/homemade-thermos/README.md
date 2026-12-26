# 🧣 Homemade insulated flask

Does water warm more slowly in a bottle wrapped in a scarf? This comparison isolates a dry covering while the [solar water heater](../../../OUTLINE.md) changes exposure to sunlight. The scarf is a simple insulating layer. A vacuum flask has a different construction.

## 🧪 Family trial

Use two matching clear plastic bottles with wide openings and lids. On a shaded indoor table away from radiators, an adult fills both with chilled water from the same jug while the child reads a depth of 6 cm on a ruler. The child winds a dry scarf or towel twice round one bottle and pushes its corner down between two layers. Keep both lids closed between observations at the start, 10 minutes and 20 minutes. These are three paired observations of one trial. The timing and suggested ages are estimates.

- **With a borrowed thermometer**, an adult takes both readings in quick succession at the same depth in the middle of the water. Use the same order each time and wait for each reading to settle. Subtract each starting temperature from its own final reading. Report a tie if the difference is too small to resolve.
- **Without a thermometer**, drop one matching ice cube into each bottle after wrapping, so that both start together. Add no more ice at the later checks. Use cubes from the same tray that pass easily through the openings. Look down through each mouth and draw the remaining ice. More ice left suggests less heat entered. The ice gives no temperature reading. If both cubes disappear before the first timed check, repeat with larger matching cubes that fit.
- **Extra layer**, repeat with fresh chilled water and one more turn of the same scarf. Keep the exposed neck, starting conditions and timing the same. Check the water or the ice inside rather than feeling the cloth.

An adult pours the water and measures together with the child. Use cold water only. Stop for spills and dry the area immediately, following [HSE guidance on wet surfaces](https://www.hse.gov.uk/cleaning/topics/slips.htm). The [family water guidance](../../guide/langs/en.md) also applies indoors. With reused bottles and household equipment, the estimated extra cost is CZK 0–5 for water and optional ice. No purchase is assumed.

## 📐 Model

The [model](scripts/homemade_thermos.py) uses [illustrative bottle dimensions](dimensions.yaml). The mesh checks measured 6 cm of water above each inner floor, a 5.2 cm opening and cap contact at 10.9 cm above the table. The diagonal of the optional 3 cm cube face is about 4.24 cm. The two 0.6 cm scarf layers increase the radius from 3.6 to 4.8 cm and leave 3.61 cm between the bottles. The extra layer reaches 5.4 cm and leaves 3.01 cm. The saved scene shows the two-layer arrangement. The bands approximate folded fabric and omit the tuck.

The static geometry establishes fit only. Heat transfer, melting time, print quality and completion by a child remain untested.

## 🧴 Bottle-in-bottle flasks

An optional printable page, *Termosky z lahví* (*Bottle-in-bottle flasks*), adds three packed flasks to the scarf pair. It holds a full-size 10 × 2 cm marking strip, the 5 × 5 cm calibration square, a row of loose parts and five pictures. The child stands the strip, with its `0` end, beside each of three large bottles 10–11 cm wide and dots 10 cm all round. An adult cuts on the dots and tapes over the cut edge; the adult symbol sits at the scissors. A layer of packing goes on each floor, then a small bottle matching the card pair, filled from the same jug with 6 cm of chilled water and closed. Picture 3 marks the 6 cm inside the small bottle, and picture 5 shows one ice cube for each of the five bottles when no thermometer is used. Its shoulder ends level with the cut edge. The gap round it is packed with cotton wool, crumpled kitchen foil or bubble wrap up to that edge. All five bottles then start together and are read as on the card at 0, 10 and 20 minutes, in a grid printed on the page. Restarting with fresh chilled water resets the test, and the flasks can be unpacked or kept.

The three flasks share the inner bottle, the water, the cut height, the packing height under the base, the closed lids, the exposed neck and the timing, so only the packing differs between them. The scarf and bare bottles stand directly on the table and the scarf is about 1.2 cm thick, so comparing a flask with the scarf crosses two constructions. The water stays chilled, as on the card, and no heat source is added. The challenge for ages 10–12 points to the page, and the adult box adds that an adult cuts the bottles and tapes the edge and that cotton wool stays away from toddlers. The extra-layer repeat above is no longer printed on the card. The model still checks it.

The [model](scripts/homemade_thermos.py) builds the three flasks for the narrowest and widest large bottle and hides them from the opening render.

| Check                                       | Large bottle 10 cm across | Large bottle 11 cm across |
| ------------------------------------------- | ------------------------- | ------------------------- |
| Gap round the small bottle (cm)             | 1.35                      | 1.85                      |
| Packing under the small bottle (cm)         | 1.15                      | 1.15                      |
| Shoulder of the small bottle (cm)           | 10.00, level with the cut | 10.00, level with the cut |
| Cap above the cut edge (cm)                 | 1.10                      | 1.10                      |
| Packing per flask (cm³)                     | 400                       | 560                       |
| Turns of 0.4 cm bubble wrap filling the gap | 3                         | 4                         |

The strip length matches the 10 cm cut, which lies below the assumed 20 cm straight wall of the large bottle. Each packing is modelled as a solid pad and band, so fibres, crumples and bubbles are idealised. The 10–11 cm width and the straight wall are design assumptions, not measurements of local bottles. A large bottle narrower than 9.3 cm leaves less than 1 cm of gap. The model makes no prediction about which packing keeps the water coldest. Cotton wool is the only item likely to be bought, foil comes from the kitchen and bubble wrap from a parcel, and current prices have not been checked. Print, physical, picture-sequence and child trials of the page are pending.

## 💡 Sources

- Science Buddies’ thermal insulation activity inspired the comparison of wrapped and bare containers. Here cold water gains heat indoors, following the [direction of heat transfer described by OpenStax](https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry).
- [OpenStax on conduction](https://openstax.org/books/college-physics-2e/pages/14-5-conduction) explains how air trapped in wool slows heat transfer. The red arrows show the direction of heat flow, with a thinner arrow through the scarf. Their widths are qualitative.
- The Scouts’ ice cube experiment inspired the visual alternative. Both cubes here start in chilled water. [OpenStax on phase transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) explains why melting ice absorbs heat.

## 🔬 Checked science

- Heat flows from the warmer room into the cold water until both are at the same temperature.[^1] The scarf slows this flow and does not stop it.
- A scarf slows heat because wool is a poor conductor, so its pockets of air keep heat from passing through quickly.[^2] A real scarf also stops moving air, which the source does not cover. The winter coat on the card rests on the same section: “thick clothing is warmer than thin clothing in winters”, fetched 2026-12-24.
- Melting ice takes in heat, so more ice left after 20 minutes means less heat got in.[^3]

## 📝 Changelog

- **v4.1** — Draw level water in the tilted jug.
- **v4.0** — Add a simpler start and a link to *Ice on metal and wood*. Redraw the illustrations in the shared style. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *A homemade flask* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Bottle-in-bottle flasks*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Replace inaccessible sources for *Homemade insulated flask* and update the supporting notes.
- **v1.1** — Add checked-science sources behind the heat, scarf and melting claims.
- **v1.0** — Introduce *A homemade flask* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "energy is transferred from the hotter to the colder object until the bodies reach thermal equilibrium". Fetched 2026-12-15.

[^2]: College Physics 2e, section 14.5 Conduction, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "these all incorporate many small pockets of air, taking advantage of air’s poor thermal conductivity". Fetched 2026-12-15.

[^3]: Chemistry 2e, section 10.3 Phase Transitions, OpenStax. <https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions>. "Fusion (melting) is an endothermic process". Fetched 2026-12-15.
