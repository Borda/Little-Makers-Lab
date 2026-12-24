# 🗺️ Finding my position

A child who sees one landmark ahead and another exactly behind stands on the line between them. That line still holds many places. A second pair of landmarks leaves one. The child guesses a letter on a large printed map, stretches two threads and reads the letter where they cross. It is a game for the table, not a field method.

## 📐 Geometry

Run `make model bearing-crossing`. The printed map measures 17 × 16 cm and its centre is the origin of all points in `dimensions.yaml`. Each thread passes over three letters. The model checks that circles and squares share only C, circles and triangles only B, and squares and triangles only F. A thread laid over the middle of the lake instead of the upper circle moves the first crossing by 30 mm. The model also rejects crowded letters, signs too close to the edge and threads that leave less than 8 cm for the coins. It does not test how well a child aligns the threads.

## 🧶 Preparation and trials

Lay the threads directly on the printed page. Nothing is cut out and the sheet can be used again. Three small coins on each end replace a helper. Small blocks work as well. Estimated consumption is under CZK 10. The timing, the grip of the coins and the readability for a child have not been tried.

## 🔬 Checked science

- Straight lines in a plane that never meet are parallel, so two parallel threads give no crossing and no position.[^1] The oldest group draws two threads that do not cross, then moves one sign.
- Two distinct straight lines that cross meet at exactly one point.[^2] The stretched threads model the two lines and pick out the single site they share. In field navigation, the crossing of measured bearings gives an estimated position.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Cardboard contour map*. Set the time to 20 minutes instead of 15. Redraw the illustrations in the shared style. Remove the picture guide. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Finding my position* and revise the trial instructions.
- Source the intersection of two bearings.
- **v1.1** — Add checked-science section with sources on parallel lines and crossing threads.
- **v1.0** — Introduce *Finding my position* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 1.2: Book 1 Definitions, Modern Geometry by Wayne Bishop, LibreTexts Mathematics. <https://math.libretexts.org/Bookshelves/Geometry/Modern_Geometry_(Bishop)/01:_Euclids_Elements_Props_1-28_of_Book_1/1.02:_Book_1_Definitions>. "straight lines which, being in the same plane and being produced indefinitely in both directions, do not meet one another in either direction" Fetched 2026-12-15.

[^2]: 2.2 Lines and half-lines, Euclidean Plane and its Relatives by Anton Petrunin, Mathematics LibreTexts, Proposition 1. <https://math.libretexts.org/Bookshelves/Geometry/Euclidean_Plane_and_its_Relatives_(Petrunin)/02:_Axioms/2.02:_Lines_and_half-lines>. "Any two distinct lines intersect at most at one point." Fetched 2026-12-16.

[^3]: Basic Land Navigation, National Wildfire Coordinating Group, p. 130, Table 6-9. <https://www.govinfo.gov/content/pkg/GOVPUB-A13-PURL-gpo249583/pdf/GOVPUB-A13-PURL-gpo249583.pdf#page=131>. "where these lines intersect is your position." Fetched 2026-12-16.
