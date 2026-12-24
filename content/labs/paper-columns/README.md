# 🏗️ Paper columns

Can a narrow tube carry as many cubes as a wide one before its wall dents or the load tips? This card explores compression down a hollow upright. The [paper bridge](../paper-bridge/README.md) explores bending across a gap.

## 🧪 Family trial

1. Clear a level indoor table. An adult cuts the 7 × 7 cm card square beforehand. The child marks one uncreased 30 × 18 cm sheet of wrapping tissue at 6 cm and 16 cm along both long edges. An adult holds the sheet taut, away from the scissors, while the child cuts between the marks. All three strips stand 18 cm high. A strip’s width becomes the distance around the column.
2. Stick half the width of an 18 cm tape strip along one 18 cm edge, with the other half on the table. Peel the tape and paper off the table together and turn them over, so the sticky half faces up on the right. Roll the left edge over and lay it on the sticky half, corners level and edges touching without overlap. The seam now lies underneath, so one child can close it without a helper. Press it from inside with a pencil, half from each end.
3. Write a guess from zero to four for each strip. Centre the same square on each tube in turn. Place the same four light 4 cm cubes one on top of another. Release gently and give each load three seconds. Keep faces clear and stop at a dent, a tilt or four cubes.
4. Record the last stable count, including zero if the square alone dents the tube. Note whether the paper buckled or the stack simply tipped. A tilt alone cannot establish buckling. Four is a lower bound when all four stay up. Keep ties and never add heavier objects to break one. If every column holds four, press the same small dent halfway up each and repeat.
5. The challenges need new tissue. The first places a finger dent at a spot the child chooses in a new 10 cm column. The second uses a 10 cm wide strip only 9 cm tall. Compare each with the full-height 10 cm result. Log creases, placement problems and help needed before drawing conclusions.

A younger helper can count the three seconds and call out a dent. The four card pictures leave the taping unclear, so two picture pages show it in seven stages. Two troubleshooting pictures cover a seam with uneven ends and a tie at four cubes.

Allow about 30 minutes for ages 7–12. The child marks, cuts, tapes and tests. The adult prepares the square and holds the sheet for two cuts. Reusing clean wrapping tissue, packaging card, household tape and borrowed blocks, ruler, pencil and scissors gives an estimated consumable cost below CZK 20 and no new tool purchases. No prices or family results have been measured.

## 📐 Geometry

The [model](scripts/paper_columns.py) uses the [dimensions in centimetres](dimensions.yaml). Blender checked all six width and height combinations. The 6, 10 and 14 cm strips gave outside diameters of 1.913, 3.186 and 4.459 cm with an illustrative 0.003 cm wall. The centred 7 cm square covered each rim. The cap and four cube meshes met at successive faces, ending at 34.18 cm for the tall columns and 25.18 cm for the short ones. The saved view shows one cube on the middle column and the other three on the table.

The seam colour represents tape. The static model checks fit only. Load capacity, seam stiffness, resistance to tipping and ease of assembly with children need a physical trial.

## 📚 Sources and choices

- [Judy Liu’s Purdue paper column demonstration](https://engineering.purdue.edu/~strsteel/PaperColumn_Liu.pdf) informed the centred load, taped joint and observation of local buckling. Here the child rolls circular tubes and adds only light cubes.
- [Xin Ning’s Caltech thesis on thin shells](https://thesis.caltech.edu/8877/) describes how small imperfections can affect buckling. A crease may affect the result, so the card leaves the ranking open.
- [CPSC toy guidance](https://www.cpsc.gov/Safety-Education/Toys) supports choosing age-appropriate blocks and keeping small parts away from children under three. The four-cube limit and three-second interval are workshop choices.

## 🔬 Checked science

- A thin paper wall under a squeezing load can buckle locally, and a paper column is a standard low-tech demonstration of it.[^1]
- Buckling is a sudden sideways deflection once the compressive load reaches a critical point.[^2]
- Small changes in the shape of a thin cylindrical shell can affect how it buckles when compressed along its axis.[^3] A crease is one possible imperfection in the paper model.
- Small parts and balls are not for children under 3, so offer only age-appropriate blocks. The cubes here are 4 cm, so the sheet's small-parts label is a caution, not a rule that they break.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Spaghetti tower*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Paper columns* and revise the trial instructions.
- **v1.1** — Cite Caltech research on how shell imperfections affect buckling.
- **v1.1** — Add checked-science sources on paper buckling and the choking-hazard safety wording.
- **v1.0** — Introduce *Paper columns* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Paper Column Demonstration, Purdue University (Judy Liu). <https://engineering.purdue.edu/~strsteel/PaperColumn_Liu.pdf>. "This is a quick, low-tech demonstration of local buckling in compression members." Fetched 2026-12-15.

[^2]: Chapter 15: Columns, Engineering LibreTexts (Strength of Materials). <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/15:_Columns>. "When the compressive load reaches a critical point, columns may undergo sudden sideways deflection, a phenomenon known as buckling." Fetched 2026-12-15.

[^3]: Imperfection Insensitive Thin Shells, Xin Ning, Caltech, abstract. <https://thesis.caltech.edu/8877/>. “The buckling of axially compressed cylindrical shells and externally pressurized spherical shells is extremely sensitive to even very small geometric imperfections.” Fetched 2026-12-20.

[^4]: Child Safety Protection Act Fact Sheet, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/282.pdf>. "CHOKING HAZARD - Small parts. Not for children under 3 yrs." Fetched 2026-12-15.
