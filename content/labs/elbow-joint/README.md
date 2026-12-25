# 💪 Elbow joint

What path does a wrist follow as the forearm turns? The [triangle frame](../triangle-brace/README.md) tests how a brace limits movement at several corners. Here a single fixed pivot lets the child trace the path of one point and check its distance from the pivot. The [muscle pair arm](../muscle-pair-arm/README.md) then moves a similar elbow with two strings.

A card arm lies on a stiff board. The upper arm with its striped sleeve is glued to the board and points to the bottom left corner. The forearm with an open hand turns around a split pin above it. A sharp pencil fits through a hole in the wrist and draws on a paper card taped to the top edge of the board. The card does not touch the pin, so the child can change it for each new try and keep the arm.

## 🧪 Family trial

Work indoors at a clear table. The printed sheet carries both pieces in one frame of 11.5 × 17 cm. The child cuts out the frame, glues it whole on thin card and cuts out both outlines. Without a printer, two strips of 12 × 4 cm with dots 2 cm from their ends give the same 8 cm between pin and wrist. They are also the simpler start.

1. An adult cuts the 20 × 24 cm board from a stiff box with strong scissors and pierces the three rings with a sharp pencil over a lump of modelling clay. Keep fingers clear.
2. The child marks a dot 10 cm from the left edge and 14 cm from the top edge of the board, glues the back of the upper arm and lays its hole over the dot. The adult pierces the board through that hole.
3. The child pushes the 15 mm split pin through the forearm, the upper arm and the board, turns the board over, spreads the legs flat and covers them with 4 cm of tape. Stop if the fastening loosens or a sharp edge appears. Keep the pin and clay away from toddlers.
4. The child folds an A4 sheet twice, cuts it into four cards and tapes one sideways under the forearm, in the middle of the top edge.
5. With the elbow straight the child draws a guess of the path. Then the pencil in the wrist hole leads the forearm from the top right to the top left.
6. For a straight, half bent and strongly bent elbow the child writes a guess and measures from the centre of the pin head to the centre of the wrist hole. Compare the differences in millimetres with the width of the marks.

The first challenge compares the shortest and longest length. The second moves the pencil to a new hole 6 cm from the pin and asks for a new guess. No picture shows the drawn line. A card that slides and a sleeve that lifts each have a fault box.

Allow about 30–55 minutes for ages 7–12. The adult cuts one board and pierces four holes, an estimated 6 to 8 minutes. Estimate under CZK 50 for the paper, one fastener, glue and tape with reclaimed card. Assume a shared pencil, coloured pencils, ruler, scissors and reusable clay. Prices, timing and suitability await a family trial.

## 📐 Geometry

The [Blender model](scripts/elbow_joint.py) uses the [dimensions in centimetres](dimensions.yaml). One [outline script](scripts/elbow_outline.py) gives the model, the drawings and the printed sheet the same shapes. The wrist hole lies 8 cm from the pin. With the elbow straight, half bent and bent through a right angle, the measured wrist centres relative to the pin were (5.657, 5.657), (0, 8) and (−5.657, 5.657) cm. All three distances measured 8.000 cm.

| Check                                                     | Result |
| --------------------------------------------------------- | ------ |
| Drawing card above the glued upper arm (cm)               | 1.50   |
| Pencil path inside the edges of the card, wrist hole (cm) | 1.77   |
| Pencil path inside the edges of the card, 6 cm hole (cm)  | 0.74   |
| Radial clearance at the pin, assumed hole and pin (cm)    | 0.06   |
| Length of each pin leg that opens under the board (cm)    | 0.98   |
| Tape past the end of each leg (cm)                        | 1.02   |

The hand reaches 14.5 cm from the pin, so the fingers pass slightly over the edge of the board. The cone of a sharp pencil passes the wrist hole with room to spare. These are ideal dimensions. Real pins, holes and pencil angles vary. The model bends to both sides in one plane and leaves out muscles and the turn of the forearm around its own length. Nobody has built this version yet. The grip of the glue, the wear of the holes, the friction at the pin, the clarity of the drawn line and handling by children are pending a family trial.

## 📚 Sources

- [BBC Bitesize, How do your muscles work?](https://bam.files.bbci.co.uk/bam/live/content/zytv7v4/pdf) is the earlier design source for a card arm joined at a split pin; unable to verify, the page could not be fetched on 2026-12-24. This version replaces the elastic muscle with a glued upper arm, a drawing card and a wrist hole for tracing.
- [US Consumer Product Safety Commission, Toys](https://www.cpsc.gov/id/Safety-Education/Toys) advises keeping small parts away from children under three.[^3]

## 🔬 Checked science

- The elbow is a hinge joint that works like a door hinge, so the pin stands for it.[^1] A real elbow also lets the forearm rotate about its own length; the card models bending in one plane only.
- A circle is every point at one fixed distance from a fixed point, so a wrist hole 8 cm from the pin stays on a circle as B turns.[^2] This is the geometry of the model, a rigid strip turning about a fixed pin. It does not describe every movement of a real arm.

## 📝 Changelog

- **v5.0** — Replace the two loose strips with an arm on a box-card board: a glued upper arm with a sleeve, a forearm with an open hand and a drawing card that can be changed. Add a printed template. Replace the toilet-roll arm with a challenge that moves the pencil hole. Update the model, drawings, faults and time. Set the time to 30–55 minutes.
- **v4.0** — Add a simpler start and a link to *Muscle pair arm*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Elbow joint* and revise the trial instructions.
- **v2.0** — Add an optional household-parts build, *Toilet-roll arm*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.
- **v1.1** — Remove the split-pin source line and add checked-science sources on the hinge and circle geometry.
- **v1.0** — Reuse shared 3D helpers for length checks.
- **v1.0** — Introduce *Elbow joint* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^3]: Toys, US Consumer Product Safety Commission. <https://www.cpsc.gov/id/Safety-Education/Toys>. "Keep small balls and toys with small parts away from children younger than age 3" Fetched 2026-12-24.

[^1]: 9.4 Synovial Joints, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/9-4-synovial-joints>. "The hinge joint of the elbow works like a door hinge." Fetched 2026-12-15.

[^2]: Circle Geometry, Australian Mathematical Sciences Institute. <https://www.amsi.org.au/teacher_modules/Circle_Geometry.html>. "A circle is the set of all points in the plane that are a fixed distance ( the radius ) from a fixed point" Fetched 2026-12-15.
