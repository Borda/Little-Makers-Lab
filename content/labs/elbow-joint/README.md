# 💪 Elbow joint

What path does a wrist follow as the forearm turns? The [triangle frame](../triangle-brace/README.md) tests how a brace limits movement at several corners. Here a single fixed pivot lets the child trace the path of one point and check its distance from the pivot.

## 🧪 Family trial

Work indoors at a clear table. Cut two 12 × 4 cm strips from a clean cereal box. Label the upper arm A and the forearm B. Mark the centre of one end square on A and both end squares on B. Each centre lies 2 cm from the short edge and 2 cm from either side. Use a landscape A4 sheet with its centre marked.

1. An adult uses a pencil over a lump of modelling clay to make the three card holes and one separate hole in the paper. Keep fingers clear. Only the free wrist hole in B needs to admit the pencil tip while drawing.
2. The adult joins B over A over the sheet at its centre with a 1.5 cm split pin. Spread its legs under the paper, cover both with 4 cm of tape and check that B turns without tearing. Stop if the fastening loosens or a sharp edge appears. Keep the pin and model away from toddlers.
3. Hold A pointing left. Aim B right, diagonally up to the right, then straight up. For each pose, predict and measure from the centre of the pin head to the centre of the wrist hole. Write centimetres in the table. Check whether the differences exceed the width of the marks.
4. Return to the right. Keep the pencil upright through the wrist hole and sweep B upwards gently. Compare the trace with the prediction. For the last challenge continue towards the upper left.

Allow about 25 minutes for ages 7–12 with an adult. Estimate under CZK 50 for the sheet, one fastener and tape with reclaimed card. Assume a shared pencil, ruler, round-tipped scissors and reusable clay. Prices, timing and suitability await a family trial.

## 📐 Geometry

The [Blender model](scripts/elbow_joint.py) uses the [dimensions in centimetres](dimensions.yaml). The 12 cm strip leaves 12 − 2 − 2 = 8 cm between hole centres. Rotating that rigid strip about a fixed pin puts the wrist on a circle of radius 8 cm. Measured wrist centres relative to the pin were (8, 0), (5.657, 5.657) and (0, 8) cm. All three radii measured 8.000 cm and both strips stayed within the sheet. The saved pose is diagonal.

The model checked the aligned holes through a 0.152 cm stack. The ideal circular shank has 0.06 cm radial clearance, with tape reaching 0.652 cm past each flattened leg. These are illustrative hardware dimensions. Real pins, holes and pencil angles vary. The model captures bending in one plane and omits muscles and forearm rotation around its own length. It cannot verify friction, the drawn line or handling by children.

## 📚 Sources

- [BBC Bitesize, How do your muscles work?](https://bam.files.bbci.co.uk/bam/live/content/zytv7v4/pdf) shows a card arm joined at a split pin. This version replaces the elastic muscle with a fixed paper background and a wrist hole for tracing.
- [Mendell Primary School, Levers and Linkages, page 1](https://static1.squarespace.com/static/6093191990322f0b6803bf2e/t/615c3aef598a5b1cbdd6970d/1633434351534/DT%2B-%2BY3-%2BAutumn%2BMTP.pdf#page=1) flags sharp split pins and recommends making holes first with a pencil over putty. An adult prepares and covers the fastener here.
- [US Consumer Product Safety Commission, Toys](https://www.cpsc.gov/id/Safety-Education/Toys) advises keeping small parts away from children under three.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Elbow joint* with Czech and English instructions, printable illustrations and a 3D assembly model.
