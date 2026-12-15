# 🧣 Homemade insulated flask

Does water warm more slowly in a bottle wrapped in a scarf? This comparison isolates a dry covering while the [solar water heater](../../../OUTLINE.md) changes exposure to sunlight. The scarf is a simple insulating layer. A vacuum flask has a different construction.

## 🧪 Family trial

Use two matching clear plastic bottles with wide openings and lids. On a shaded indoor table away from radiators, fill both with chilled water from the same jug to a depth of 6 cm. Wrap only the right bottle in a dry scarf or towel. Keep both lids closed between observations at the start, 10 minutes and 20 minutes. These are three paired observations of one trial. The timing and suggested ages are estimates.

- **With a borrowed thermometer**, an adult takes both readings in quick succession at the same depth in the middle of the water. Use the same order each time and wait for each reading to settle. Subtract each starting temperature from its own final reading. Report a tie if the difference is too small to resolve.
- **Without a thermometer**, add one matching ice cube to each bottle at the start. Use cubes from the same tray that pass easily through the openings. Look down through each mouth and draw the remaining ice. More ice left suggests less heat entered. The ice gives no temperature reading. If both cubes disappear before the first timed check, repeat with larger matching cubes that fit.
- **Extra layer**, repeat with fresh chilled water and one more turn of the same scarf. Keep the exposed neck, starting conditions and timing the same. Check the water or the ice inside rather than feeling the cloth.

An adult supervises pouring and handles the thermometer. Use cold water only. Stop for spills and dry the area immediately, following [HSE guidance on wet surfaces](https://www.hse.gov.uk/cleaning/topics/slips.htm). The [family water guidance](../../guide/langs/en.md) also applies indoors. With reused bottles and household equipment, the estimated extra cost is CZK 0–5 for water and optional ice. No purchase is assumed.

## 📐 Model

The [model](scripts/homemade_thermos.py) uses [illustrative bottle dimensions](dimensions.yaml). The mesh checks measured 6 cm of water above each inner floor, a 5.2 cm opening and cap contact at 10.9 cm above the table. The diagonal of the optional 3 cm cube face is about 4.24 cm. The two 0.6 cm scarf layers increase the radius from 3.6 to 4.8 cm and leave 3.61 cm between the bottles. The extra layer reaches 5.4 cm and leaves 3.01 cm. The saved scene shows the two-layer arrangement. The bands approximate folded fabric and omit the tuck.

The static geometry establishes fit only. Heat transfer, melting time, print quality and completion by a child remain untested.

## 💡 Sources

- Science Buddies’ thermal insulation activity inspired the comparison of wrapped and bare containers. Here cold water gains heat indoors, following the [direction of heat transfer described by OpenStax](https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry).
- [OpenStax on conduction](https://openstax.org/books/college-physics-2e/pages/14-5-conduction) explains how air trapped in wool slows heat transfer. The red arrows show the direction of heat flow, with a thinner arrow through the scarf. Their widths are qualitative.
- The Scouts’ ice cube experiment inspired the visual alternative. Both cubes here start in chilled water. [OpenStax on phase transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) explains why melting ice absorbs heat.

## 🔬 Checked science

- Heat flows from the warmer room into the cold water until both are at the same temperature.[^1] The scarf slows this flow and does not stop it.
- A scarf slows heat because wool is a poor conductor, so its pockets of air keep heat from passing through quickly.[^2] A real scarf also stops moving air, which the source does not cover.
- Melting ice takes in heat, so more ice left after 20 minutes means less heat got in.[^3]

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Homemade insulated flask* and update the supporting notes.
- **v1.1** — Add checked-science sources behind the heat, scarf and melting claims.
- **v1.0** — Introduce *A homemade flask* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 2, section 1.4 Heat Transfer, Specific Heat, and Calorimetry, OpenStax. <https://openstax.org/books/university-physics-volume-2/pages/1-4-heat-transfer-specific-heat-and-calorimetry>. "energy is transferred from the hotter to the colder object until the bodies reach thermal equilibrium". Fetched 2026-12-15.

[^2]: College Physics 2e, section 14.5 Conduction, OpenStax. <https://openstax.org/books/college-physics-2e/pages/14-5-conduction>. "these all incorporate many small pockets of air, taking advantage of air’s poor thermal conductivity". Fetched 2026-12-15.

[^3]: Chemistry 2e, section 10.3 Phase Transitions, OpenStax. <https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions>. "Fusion (melting) is an endothermic process". Fetched 2026-12-15.
