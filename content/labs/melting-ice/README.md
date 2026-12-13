# 🧊 Ice on metal and wood

Which surface shows a puddle beside the ice first? The child predicts, watches each pair and compares the times. For younger children an adult can read the stopwatch and write down what the child points out. Ages 4–12 and 20 minutes are estimates with the ice already frozen and both surfaces at room temperature. Allow longer if the surfaces need time to dry or warm back up.

## 🧪 Family trial

1. Choose a level indoor table away from sunlight and heaters. Start with a dry metal tray and a dry wooden board of similar size at room temperature.
2. Keep six matching cubes in the freezer until needed. For each trial an adult places a fresh pair simultaneously, flat faces down, one in the centre of each surface. Start at contact.
3. Watch for a visible pool extending beyond each cube. Record each first sighting in seconds from the same start. Equal readings are possible. A dash means no visible pool by 120 seconds. Compare the remaining ice too.
4. An adult clears the ice, dries the surfaces and lets them return to room temperature before the next pair. Reset the timer each time. Run three pairs in all. For the optional position test, swap the surfaces and use two more matching cubes.

The [University of Iowa activity](https://pressbooks.uiowa.edu/8thgradescience/chapter/chapter-1/) compares melting on different materials. The [University of Oregon demonstration](https://pages.uoregon.edu/physdemo/Additional_Resources/Lund_Writeups/ConductionPlates.html) explains why room-temperature metal can deliver heat to ice more rapidly than an insulator. The arrows in the drawing show this difference qualitatively.

The 120-second window is a design choice for observing the first puddle. [Wood can absorb water](https://extension.oregonstate.edu/catalog/pub/em8600). Surface finish, contact area, thickness and heat capacity can all affect this comparison. The observations describe these two objects and cannot give a numerical thermal conductivity.

## 🧑 Safety and supplies

Stay with the child throughout. The adult handles the ice and keeps it away from mouths because [small, hard objects pose a choking risk](https://www.nhs.uk/baby/first-aid-and-safety/first-aid/how-to-stop-a-child-from-choking/). Use smooth edges. Stop and dry spills immediately. Follow the [family water guidance](../../guide/langs/en.md).

Estimated extra cost is CZK 0–5 for ice made at home. Reuse or borrow a tray or baking sheet, a chopping board and a stopwatch or clock with a second hand. No purchases or retail price checks are assumed.

## 📐 Model

The [Blender assembly](scripts/melting_ice.py) uses [illustrative dimensions in centimetres](dimensions.yaml). All three trials start with the same geometry. The model check measured two 3 cm cubes centred on 14 × 16 cm surfaces, 2 cm apart. The ice touches the metal at 0.2 cm above the counter and the wood at 1.4 cm. The closest tray lip is 5.2 cm from the ice and the closest board edge is 5.5 cm away.

The static scene checks placement only. Heat flow, puddle visibility, timing, physical trials and completion by children remain unverified.

## 📝 Changelog

- **v1.0** — Introduce *Ice on metal and wood* with Czech and English instructions, printable illustrations and a 3D assembly model.
