# 🏔️ Model of rock folding

How high does the yellow band reach as the ends move together? The child traces a visible layer through a bend. In the separate drilling idea the question is what lies below the surface.

## 🧪 Family trial

On a smooth, washable indoor table, press out three strips of soft children’s modelling clay, each 12 × 2 cm and about 3 mm thick. Use contrasting colours with yellow in the middle. Stack the strips and align the ends. Predict the height in millimetres for all three stages.

Start with the flat stack. Measure straight between the ends along the table. Push the two short ends in evenly, moving each end 1 cm per stage. Stop at 10 cm and again at 8 cm. Use the same stack, surface and viewing side throughout. Do not lift the middle. For each of the three spans, look from the side and read the highest point of the upper edge of the yellow stripe, with zero at table level. If the clay spreads sideways, record that result too. If the layers tear or separate, stop and start again with fresh, softer strips. For the thickness challenge use 6 mm strips and keep the starting length, width and end spacings unchanged.

The [National Park Service mountain building activity](https://www.nps.gov/flfo/learn/kidsyouth/mountain-building-pictures.htm) illustrates compression with a folded towel. Here three clay colours make one layer easy to follow at measured intervals. The [geology of Death Valley](https://www.nps.gov/deva/learn/nature/faults.htm) gives an example of real folds formed under compression. The model represents the change in shape only. It cannot reproduce conditions underground or determine the time and force needed to bend rock.

An adult supervises and checks the age label. Choose ready-to-use clay approved for the child’s age, keep it out of mouths and away from food, and wash hands after handling it.

Allow about 20 minutes for ages 7–12 with an adult. Estimate CZK 50–120 for a small pack of clay, CZK 50 for a millimetre ruler and CZK 10 for a pencil. Reuse supplies where available. These are planning estimates without a local price check or recorded purchase.

## 📐 Geometry

The [model](scripts/rock_folds.py) uses the [dimensions](dimensions.yaml) to draw one possible arch at each shortened span. It fits the rise to the strip’s original path length. Increasing the vertical thickness in inverse proportion to the span preserves volume at constant width. Decorative edge rounding follows measurement.

`make model rock-folds` checked end spacings of 12, 10 and 8 cm. Each strip measured 12 cm along its profile and 2 cm across with a volume of 7.2 cm³. The 6 mm challenge strips each measured 14.4 cm³ at an 8 cm span. Both ends of the bottom strip met the table and the adjoining layers met along their shared faces. The opening shows the 10 cm stage. Actual clay may thicken, slip or form several folds. Physical assembly, printing and child trials remain pending.

## 🔬 Checked science

- Rock layers bend into folds when tectonic forces put stress on them and the rock bends instead of breaking.[^1] The model uses soft clay pushed by hand, while real rock folds slowly, deep underground, often under heat and great pressure, so the model shows the shape only.
- Pushing the ends of layers together makes them wrinkle up in the middle.[^2] The same source uses a stack of blankets pushed together, which is the idea the clay strips copy.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Model of rock folding* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add paper to the supplies, clarify the push steps and rewrite the fold reason.
- **v1.0** — Introduce *Model of rock folding* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tectonic Folding, National Park Service. <https://www.nps.gov/articles/tectonic-folding.htm>. "Folding occurs when tectonic processes put stress on a rock, and the rock bends, instead of breaking." Fetched 2026-12-15.

[^2]: Tectonic Folding, National Park Service. <https://www.nps.gov/articles/tectonic-folding.htm>. "Think of a stack of blankets on a table top that you push together so that they wrinkle up." Fetched 2026-12-15.
