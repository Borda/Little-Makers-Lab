# 🏗️ Paper columns

Can a narrow tube carry as many cubes as a wide one before its wall dents or the load tips? This card explores compression down a hollow upright. The [paper bridge](../paper-bridge/README.md) explores bending across a gap.

## 🧪 Family trial

1. Clear a level indoor table. Cut one uncreased sheet of wrapping tissue into 6, 10 and 14 cm widths across its 30 cm edge. All three strips stand 18 cm high. An adult helps cut and hold the edges flush as the child tapes each full seam. A strip’s width becomes the distance around the column. Wider tubes use more of the sheet.
2. Predict a count from zero to four for each strip. Centre the same light 7 × 7 cm card on each tube in turn. Place the same four light 4 cm cubes in the same order, centred one on top of another. Release gently and give each load three seconds. Keep faces clear and stop at a dent, a tilt or four cubes.
3. Record the last stable count, including zero if the card alone dents the tube. Note whether the paper buckled or the stack simply tipped. A tilt alone cannot establish buckling. Four is a lower bound when all four stay up. Keep ties and never add heavier objects to break one.
4. For the optional height test, make fresh 9 cm tubes of the same widths from matching tissue with 9 cm seams. Compare each with its own full-height result. Log creases, placement problems and help needed before drawing conclusions.

Allow about 30 minutes for ages 7–12 with help. Reusing clean wrapping tissue, packaging card, household tape and borrowed blocks, ruler and scissors gives an estimated consumable cost below CZK 20 and no new tool purchases. No prices or family results have been measured.

## 📐 Geometry

The [model](scripts/paper_columns.py) uses the [dimensions in centimetres](dimensions.yaml). Blender checked all six width and height combinations. The 6, 10 and 14 cm strips gave outside diameters of 1.913, 3.186 and 4.459 cm with an illustrative 0.003 cm wall. The centred 7 cm square covered each rim. The cap and four cube meshes met at successive faces, ending at 34.18 cm for the tall columns and 25.18 cm for the short ones. The saved view shows one cube on the middle column and the other three on the table.

The seam colour represents tape. The static model checks fit only. Load capacity, seam stiffness, resistance to tipping and ease of assembly with children need a physical trial.

## 📚 Sources and choices

- [Judy Liu’s Purdue paper column demonstration](https://engineering.purdue.edu/~strsteel/PaperColumn_Liu.pdf) informed the centred load, taped joint and observation of local buckling. Here the child rolls circular tubes and adds only light cubes.
- [NASA’s guide to thin cylindrical shells](https://ntrs.nasa.gov/citations/20205011530) describes buckling and sensitivity to imperfections. A crease may affect the result, so the card leaves the ranking open.
- [CPSC toy guidance](https://www.cpsc.gov/Safety-Education/Toys) supports choosing age-appropriate blocks and keeping small parts away from children under three. The four-cube limit and three-second interval are workshop choices.

## 📝 Changelog

- **v1.0** — Introduce *Paper columns* with Czech and English instructions, printable illustrations and a 3D assembly model.
