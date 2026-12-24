# 🏔️ Model of rock folding

How high does the yellow band reach as the ends move together? The child traces a visible layer through a bend. In the separate drilling idea the question is what lies below the surface.

## 🧪 Family trial

On a smooth, washable indoor table, roll soft children’s modelling clay into three rolls, each 12 cm long and about 9 mm thick. Press each into a strip 12 × 2 cm and about 3 mm thick. Use contrasting colours with yellow in the middle. Draw 3 cm lines on a sheet of paper at 0, 1, 2, 10, 11 and 12 cm. Stack the strips across the lines from 0 to 12 and predict the height at both shorter gaps.

Hold a 2 × 10 cm card upright beside the layers and mark the highest point of the upper edge of the yellow layer. Lay the card down and measure in millimetres from its bottom edge. This avoids the blank margin before zero on many rulers and lets the child measure alone. Push both short ends in evenly to lines 1 and 11, then to lines 2 and 10, so the gap is 10 cm and then 8 cm. Use the same card, surface and viewing side throughout. Do not lift the middle. If the clay sticks to the paper, only thickens or tears, follow the two fault boxes. For the older challenge, shape new strips, hold one end still and move the other by 2 cm.

The [National Park Service mountain building activity](https://www.nps.gov/flfo/learn/kidsyouth/mountain-building-pictures.htm) illustrates compression with a folded towel. Here three clay colours make one layer easy to follow at measured intervals. The [geology of Death Valley](https://www.nps.gov/deva/learn/nature/faults.htm) gives an example of real folds formed under compression. The model represents the change in shape only. It cannot reproduce conditions underground or determine the time and force needed to bend rock.

An adult checks the age label. Choose ready-to-use clay approved for the child’s age, keep it out of mouths and away from food, and wash hands after handling it.

Allow about 25 minutes for ages 7–12. The child does every step; the adult prepares the table and the clay. Estimate CZK 50–120 for a small pack of clay, CZK 50 for a millimetre ruler and CZK 10 for a pencil. Reuse supplies where available. These are planning estimates without a local price check or recorded purchase.

## 📐 Geometry

The [model](scripts/rock_folds.py) uses the [dimensions](dimensions.yaml) to draw one possible arch at each shortened span. It fits the rise to the strip’s original path length. Increasing the vertical thickness in inverse proportion to the span preserves volume at constant width. Decorative edge rounding follows measurement.

`make model rock-folds` checked end spacings of 12, 10 and 8 cm. Each strip measured 12 cm along its profile and 2 cm across with a volume of 7.2 cm³. Both ends of the bottom strip met the table and the adjoining layers met along their shared faces. The opening shows the 10 cm stage. Actual clay may thicken, slip or form several folds. Physical assembly, printing and child trials remain pending.

## 🔬 Checked science

- Rock layers bend into folds when tectonic forces put stress on them and the rock bends instead of breaking.[^1] The model uses soft clay pushed by hand, so it shows the shape only.
- Pushing the ends of layers together makes them wrinkle up in the middle.[^2] The same source uses a stack of blankets pushed together, which is the idea the clay strips and the rug in the explanation copy.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Fossils in cliffs*. Set the time to 25 minutes instead of 20. Redraw the illustrations in the shared style. Add a picture guide of 3 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Model of rock folding* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add paper to the supplies, clarify the push steps and rewrite the fold reason.
- **v1.0** — Introduce *Model of rock folding* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Tectonic Folding, National Park Service. <https://www.nps.gov/articles/tectonic-folding.htm>. "Folding occurs when tectonic processes put stress on a rock, and the rock bends, instead of breaking." Fetched 2026-12-15.

[^2]: Tectonic Folding, National Park Service. <https://www.nps.gov/articles/tectonic-folding.htm>. "Think of a stack of blankets on a table top that you push together so that they wrinkle up." Fetched 2026-12-15.
