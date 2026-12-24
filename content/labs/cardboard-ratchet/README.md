# ⚙️ Cardboard ratchet

Count how many teeth of a card wheel pass a springy strip in each direction. The child starts from the same coloured tooth, turns gently for one turn at most and stops when the wheel stops. Pulling the strip away is the control: both directions then turn freely. Letting go of the strip resets the test.

## 🔎 Design and sources

- [LEGO Education, Pawl and Ratchet](https://education.lego.com/en-us/lessons/spm/pawl-and-ratchet/) describes how a pawl follows the teeth in one direction and blocks reverse movement. This model replaces the hinged pawl with a flexible card strip and makes the wheel directly accessible at tabletop scale.
- The strip stands on its long edge. Card bends easily across its thickness and hardly at all across its width, so a strip lying flat would jam or ride over the wheel instead of springing aside. A foot folded towards the child holds the strip upright and takes the tape.
- A 4 × 4 cm square of thick cardboard raises the wheel, so its thin edge meets the face of the strip and not the fold at the bottom.
- The [full-size sheet](drawings/craft.svg) carries the wheel and the strip. It replaces the compass and folding work, so a child from about seven can mark and cut both parts. It also replaces the earlier cap and toothpick ratchet, where an adult did almost every step and which needed three split pins and an elastic band.
- The adult cuts the base from thick cardboard beforehand and pierces three holes over spare cardboard. The child cuts, stacks, opens the pin, tapes, tests and counts. Taped pin ends stay under the base, and the base is taped to the table.
- The challenge for ages 10–12 moves the strip to the left of the tooth. Its end then rests on a slope, so the straight edge no longer pushes on it and the geometry lets teeth pass both ways. This is a prediction from the drawing, not a physical trial.
- The card asks the child to stop pedalling on a bicycle and listen. A [freewheel patent](https://patents.google.com/patent/US6202813B1/en) describes that noise as pawls that "chatter against the teeth surfaces of the ratchet teeth". Fetched 2026-12-23. It is a design record, so the card asks what the child hears and states no fact.
- Work on an indoor table. Keep the awl and the pin away from small children. [CPSC toy safety guidance](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf).
- Estimated consumables cost CZK 5–20 for card, glue, tape and one split pin, with cardboard from used boxes. No purchases recorded.

## 📐 Geometry

Results from `make model cardboard-ratchet`.

| Check                | Result                                                             |
| -------------------- | ------------------------------------------------------------------ |
| Wheel                | Ø 14 cm, 8 teeth, straight edges 1.75 cm long                      |
| Contact              | the strip's end meets the straight edge 0.90 cm from the tooth tip |
| Passing tooth        | pushes the strip's end up to 1.15 cm aside, surface strain 0.45%   |
| Foot                 | starts 2.07 cm outside the path of the teeth                       |
| Heights              | wheel 0.60 cm above the table, strip up to 1.80 cm                 |
| Pin                  | bore clearance 0.023 cm, legs reach 1.34 cm below the base         |
| Strip on either side | both positions fit on the 21 × 18 cm base                          |

The wheel stops at 14 cm so that it fits a base cut from an ordinary box and stays flat on its small support. Strip stiffness, spring back, the holding force, the 1:1 print and child trials are pending.

## 🔬 Checked science

- A pawl resting against the teeth of a ratchet wheel lets it turn one way only.[^1]
- In the free direction the pawl slides over the teeth. In the other direction it catches against the steep face.[^2]
- A ratchet can slip back a little before it catches. Closer tooth spacing reduces the maximum backward travel.[^3]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Comb siren*. Set the suggested age to 7–12 instead of 8–12. Set the time to 45 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v3.0** — Add family play and discovery tasks to *Cardboard ratchet* and revise the trial heading.

- **v2.0** — Add an optional household-parts build, *Cap and toothpick ratchet*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.

- **v1.1** — Replace inaccessible sources for *Cardboard ratchet* and update the supporting notes.

- **v1.1** — Rewrite the cardboard circle steps and test order, and add checked-science sources.

- **v1.0** — Introduce *Cardboard ratchet* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "ratchet wheel prevents backward motion at tooth boundaries" Fetched 2026-12-20.

[^2]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "the pawl will gently slide over the teeth" Fetched 2026-12-20.

[^3]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "maximum distance equal to the spacing between the teeth" Fetched 2026-12-20.
