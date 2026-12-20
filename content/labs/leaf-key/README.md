# 🌿 Leaf identification key

Build a key for three culinary herbs and then apply it to a second leaf from each herb. Leaf arrangement uses positions on a stem. Here a pair of decisions based on the blade identifies a leaf from a known set.

## 🧪 Family trial

Use an indoor table, six clean leaves from labelled kitchen herbs, three paper scraps and a pencil. The adult selects intact leaves with clearly different features for the references and the test, then presents the three test leaves one at a time in a mixed order without giving the names. Point the reference leaves in the same direction. Put rosemary on card 1, spearmint on card 2 and smooth-edged sweet basil on card 3. Use the same questions in order for each test leaf. The child records a name before checking it with the adult. If a margin is damaged or a specimen does not fit the pictured traits, set it aside and ask the adult for an intact sample with clear features.

Allow about 20 minutes for ages 6–12 with an adult. Estimated extra consumable and tool cost is CZK 0 with borrowed herbs, a pencil and reused paper. Local purchase prices, a physical trial and a child trial are pending.

## 🌱 Evidence

Blade shape and margin are common features in identification. The key adapts this approach to three known herbs and cannot establish the identity or safety of an unfamiliar plant. [NC State Extension on botany](https://content.ces.ncsu.edu/extension-gardener-handbook/3-botany)

The model depicts needle-shaped rosemary, toothed spearmint and one smooth-edged form of basil. Real leaves differ with cultivar and growing conditions. [Rosemary](https://plants.ces.ncsu.edu/plants/salvia-rosmarinus/), [spearmint](https://plants.ces.ncsu.edu/plants/mentha-spicata/) and [basil](https://plants.ces.ncsu.edu/plants/ocimum-basilicum/)

Use kitchen herbs of known origin and observe without tasting. [NHS on poisoning](https://www.nhs.uk/conditions/poisoning/)

## 📐 Geometry

The [model](scripts/leaf_key.py) uses the [illustrative dimensions](dimensions.yaml) to lay out the three reference samples. Leaf shape and card fit describe the scene. The model check measured rosemary at 2.4 × 0.28 cm, spearmint at 4.5 × 1.8 cm and basil at 5.1 × 3.2 cm. Minimum margins on the reference cards were 2.05, 1.00 and 0.70 cm. Each blade was 0.012 cm above its card at its lowest point.

## 🔬 Checked science

- Leaf edges are useful for telling some plants apart.[^1] The claim that a field guide names trees by splitting choices in the same way is unable to verify, so the card no longer states it.
- Rosemary has needle-like leaves.[^2]
- Spearmint leaves look wrinkled and have toothed edges.[^3] The source calls the toothing dentate and serrate, so the edge is a sawlike row of teeth.
- Sweet basil has a smooth leaf edge and a glossy leaf.[^4] The card shows one smooth-edged form, and the source does not say that every cultivar looks alike.
- Certain plants can cause poisoning, so the herbs are kitchen herbs of known origin and are not tasted.[^5]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Leaf identification key* and revise the trial instructions.
- **v1.1** — Add checked-science sources and replace the mint challenge with a leaf-pair direction question.
- **v1.0** — Introduce *Leaf identification key* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]:
    3. Botany, NC State Extension. <https://content.ces.ncsu.edu/extension-gardener-handbook/3-botany>. "Leaf margins are especially useful in the identification of some plants" Fetched 2026-12-15.

[^2]: Salvia rosmarinus (Rosemary), North Carolina Extension Gardener Plant Toolbox, NC State Extension. <https://plants.ces.ncsu.edu/plants/salvia-rosmarinus/>. "Linear, needle-like, opposite leaves are green on the upper surface and white and tomentose on the undersides" Fetched 2026-12-15.

[^3]: Mentha spicata (Spearmint), North Carolina Extension Gardener Plant Toolbox, NC State Extension. <https://plants.ces.ncsu.edu/plants/mentha-spicata/>. "it has a wrinkled appearance because of the indentations along its veins" Fetched 2026-12-15.

[^4]: Ocimum basilicum (Basil), North Carolina Extension Gardener Plant Toolbox, NC State Extension. <https://plants.ces.ncsu.edu/plants/ocimum-basilicum/>. "Ovate in shape with smooth margins and slight bulging between the veins." Fetched 2026-12-15.

[^5]: Poisoning, NHS. <https://www.nhs.uk/conditions/poisoning/>. "certain plants and mushrooms" Fetched 2026-12-15.
