# 🧲 Magnetic Sorter

Which objects will an ordinary fridge magnet pick up? This chapter 17 card sorts three familiar objects by a lift test. Steel and aluminium make a useful pair because both are metals. The neighbouring [Magnet and clip](../magnet-layers/README.md) activity uses a single object to compare different distances.

## 🧪 Family trial

Use one large, ordinary cased fridge magnet and three samples of equal length. Draw two result spaces on an A4 sheet. Test one sample at a time on the same wooden table, bringing the centre of the same face into contact with the middle of the sample without sliding or pressing. Lift straight up slowly each time. Count a yes when the entire sample comes off the table with the magnet. Record the prediction and result before sorting the sample. If the steel clip stays put, try another suitable household or borrowed magnet and restart. Without a positive clip result, stop and check the sample and magnet. If a piece catches on the case, put it flat and repeat.

The [Maryland State Department of Education comparison](https://mcap.msde.maryland.gov/public/objects-attracted-by-magnets) documents steel paper clips and aluminium foil as a contrasting pair. This adaptation sets the same contact test for both and adds card as a nonmetal sample. The test indicates whether these objects lift with this magnet and setup. Differences in shape, mass and contact area preclude ranking magnetic attraction by strength.

## 🧑 Safety and supplies

Test indoors with an adult supervising. Use a single ordinary fridge magnet at least 5 cm in diameter in a rigid intact case. Exclude small, loose and powerful magnets. Stop immediately if the case is damaged or any part comes loose. Keep the samples and magnet away from mouths, noses and younger children. Seek medical care immediately for suspected magnet ingestion, even if there are no symptoms. [Health Canada magnet safety guidance](https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html)

The 20-minute duration and ages 7–12 are estimates. Allow CZK 0 with paper, card and foil scraps, existing stationery and a suitable magnet already at home or borrowed. No purchases or prices have been verified.

## 📐 Geometry

The [Blender model](scripts/magnetic_sorter.py) checked the [dimensions](dimensions.yaml) against evaluated mesh bounds. The measured clip is 5.00 × 1.40 × 0.12 cm. The folded foil and the card each measure 5.00 × 3.00 cm in plan, with illustrative thicknesses of 0.08 and 0.16 cm. The modelled magnet is 5.00 cm across and 1.25 cm tall. Each of the two measured 14.83 × 21.00 cm fields can hold all three samples. All samples rest flat and clear of the sheet and each other.

The opening shows the sorting sheet before labelling, with all samples awaiting their tests. Magnetic behaviour, physical print and family trials remain pending.

## 🔬 Checked science

- A magnet attracts iron.[^1]
- A steel paper clip is an iron alloy, so it contains iron.[^2] The page says steel is made from iron, with small amounts of carbon and other metals added. Some stainless steels are not magnetic, which is why the card says “steel clip” and not “any steel”.
- Aluminium is only weakly attracted to a magnet, so foil does not lift with a fridge magnet.[^3] Aluminium is not entirely unmagnetic, only far too weak to lift foil. The card’s “has none, so it stays put” is the everyday observation.
- A swallowed magnet needs urgent medical help even without symptoms.[^4] The Health Canada page cited in the safety section opens in a browser but blocks scripted checks.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Magnetic Sorter* and revise the trial instructions.
- **v1.2** — Explain the foil reason and add checked magnet and steel sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Magnetic Sorter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Magnets, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/22-1-magnets>. "All magnets attract iron, such as that in a refrigerator door." Fetched 2026-12-15.

[^2]: 19.1 Occurrence, Preparation, and Properties of Transition Metals and Their Compounds, Chemistry 2e, OpenStax. <https://openstax.org/books/chemistry-2e/pages/19-1-occurrence-preparation-and-properties-of-transition-metals-and-their-compounds>. "Steel is made from iron by removing impurities and adding substances such as manganese, chromium, nickel, tungsten, molybdenum, and vanadium" Fetched 2026-12-15.

[^3]: Diamagnetism, Exploratorium. <https://annex.exploratorium.edu/wsw/progress_snacks/diamagnetism_www/>. "Paramagnetic materials, such as aluminum, are weakly attracted to both poles of a magnet." Fetched 2026-12-15.

[^4]: Fresh warning on dangers of swallowing mini toy magnets, Cambridge University Hospitals NHS Foundation Trust. <https://www.cuh.nhs.uk/news/fresh-warning-on-dangers-of-swallowing-mini-toy-magnets/>. "If you think your child may have ingested magnets, seek urgent medical attention even if they are well, with no symptoms." Fetched 2026-12-15.
