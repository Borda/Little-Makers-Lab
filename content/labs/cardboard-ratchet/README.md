# ⚙️ Cardboard ratchet

Compare gentle clockwise and anticlockwise turns of one toothed wheel. Start from the same marked tooth, lift the strip between attempts to reset and record whether two teeth pass. Lift the strip for the control, then put it back and repeat the first comparison to check that the setup stayed put.

## 🔎 Design and sources

- [LEGO Education, Pawl and Ratchet](https://education.lego.com/en-us/lessons/spm/pawl-and-ratchet/) describes how a pawl follows the teeth in one direction and blocks reverse movement. This model replaces the hinged pawl with a flexible card strip and makes the wheel directly accessible at tabletop scale.
- Work on an indoor table. Use thin cereal-box card for the wheel and a springy strip. An adult cuts the teeth and pierces both layers, then covers the loose split pin legs with tape under the base. Stop at a jam. Keep sharp and small parts under adult control. [CPSC toy safety guidance](https://www.cpsc.gov/s3fs-public/pdfs/blk_pdf_281.pdf).
- Estimated consumables cost CZK 5–20 for card, tape and one split pin. Reuse scissors, ruler, pencil and compass. No purchases recorded.

## 📐 Geometry

The 8 cm disc has eight teeth with 1.00 cm radial faces. The strip tip reaches 0.50 cm into that radial range, and the 0.25 cm shaft clears the bore by at least 0.023 cm radially. The model checks alignment and clearance. Strip stiffness, actual engagement, print and child trials are pending.

## 🧢 Cap ratchet

The optional [cap ratchet sheet](drawings/craft.svg) rebuilds the ratchet from parts that do not bend: two matching plastic bottle caps, toothpick teeth, a toothpick pawl, three split pins and a small elastic band. The card route is unchanged. Its last challenge now asks the child to build the cap ratchet and predict which way it turns easily, and the card footer links to the sheet. The challenge with a longer strip was dropped to make room.

- Picture 1 is a full-size hole pattern for the bare base. It shows two matching 3 cm caps, 1.1 cm high. The child lays it on the 14 × 12 cm base, and an adult pricks the three crosses for the wheel pin, the pawl pin and the stop pin. Picture 2 is a full-size paper disc for the wheel cap, and the adult symbol under its scissors shows that an adult cuts it out. Its eight lines run along tangents to a small circle round the pin, so every tooth leans the same way.
- Picture 3 gives the full toothpick length of 6.5 cm. An adult halves four toothpicks for eight teeth and cuts a fifth to 5 cm for the pawl. Each tooth lies on a disc line with its point in and its blunt end out. Tape over the middle runs over the cap rim and down its wall, so it holds the disc and all eight teeth. The pawl's cut end is its blunt tip. Its pointed tail is taped on the second cap beside the pin head.
- Picture 5 shows three split pins with 2 cm legs. Two enter head up and fold loose under the base, with tape over the ends. Both caps turn on split pins, open side down. The card wheel comes off first, and the same base is used. The third split pin goes up through the base from below with its legs closed, as a stop, and tape wraps its tips. The elastic is wrapped round the pawl and the stop, so it only pulls the pawl back against the stop after a tooth has pushed it aside. Picture 6 pairs the ringed stop pin in the whole assembly with an enlarged top view in the same orientation as picture 1: the pawl tail taped on its cap beside the pin head, the taped tips of the standing pin and the elastic wrapped twice round the pin and the pawl, with a wrap arrow.
- The test repeats the card's comparison: from the same marked tooth, turn gently clockwise (A), then anticlockwise (B), and record whether two teeth pass. Turn in the free direction until the marked tooth returns to the pawl before trying the other direction. A red dot beside each record box repeats the red start tooth of picture 7.
- The adult box adds cutting the toothpicks and keeping toothpicks from toddlers. The sheet's hint says that an adult cuts disc 2 and the toothpicks and pierces the crosses and caps, and the child tapes the standing pin tips. The adult covers sharp points with tape and fits the small elastic band as shown in picture 6. Taping over the cap rim is shown in picture 4 only, because the hint box has no room for it. Hot glue is left out by design. Tape holds the teeth, and no hot part is needed. A metal can lid is not used: it would need a hole punched through metal for the pin, which leaves a sharp burr.

Model results from `make model cardboard-ratchet`. The script builds the cap ratchet beside the card and hides it from renders, so the opening image is unchanged.

| Check                              | Result                                                                                                                  |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Teeth                              | 8 toothpick halves 3.25 cm long, blunt ends at radius 3.372 cm, lean 18.1° at the pawl                                  |
| Tooth on the cap                   | 1.200 cm under the tape, 2.050 cm past the cap rim                                                                      |
| Gaps on the wheel cap              | 0.064 cm between neighbouring teeth, 0.390 cm from the pin head                                                         |
| Pawl                               | tip 2.9 cm from the wheel pin, 5 cm long, 1.775 cm on its cap, 0.090 cm from its pin head                               |
| Clearances round the turning teeth | pawl cap 0.808 cm, stop pin 0.311 cm; stop pin to pawl cap 0.310 cm                                                     |
| Turning anticlockwise              | a tooth meets the pawl's blunt tip and pushes it 14.0° towards the wheel                                                |
| Turning clockwise                  | a tooth meets the pawl's side 2.02 cm from the tip                                                                      |
| Between clicks                     | the teeth touch the resting pawl for 38.3° of each 45°                                                                  |
| Swing to let a tooth pass          | 9.0°, stretching the elastic 0.29 cm at the stop                                                                        |
| Heights                            | teeth and pawl 1.40–1.60 cm above the table, stop pin top 2.00 cm                                                       |
| Fit range                          | toothpicks 5.75–6.8 cm long work in the same layout (checked 5–8 cm); 2 cm split pins fold under caps up to 1.2 cm tall |

In plan, the pawl's blunt tip is a flat face and its long side is a slope. A tooth turning one way meets the tip end-on. A tooth turning the other way meets the side at an angle and pushes the pawl outward. The teeth lean so that a push on the tip tightens the catch, and the pawl's own pin sits on the far side of the pawl for the same reason.

This is a geometry check. The cap size (Ø 3 cm, 1.1 cm high), the toothpick size (6.5 × 0.2 cm) and the 2 cm split pin legs are design assumptions, not measured local parts. Taller caps need longer split pins. Tape grip on the caps, elastic tension and whether a tooth shifts under a firm push still need a physical build and a child trial. The teeth and the pawl lie at the same height only when the two caps match. Estimated material cost is CZK 50–100 for a pack of toothpicks, two extra split pins and an elastic band, with reused caps. No prices have been checked. The full-size pictures use the values in `dimensions.yaml` and must be redrawn if they change.

## 🔬 Checked science

- A pawl resting against the teeth of a ratchet wheel lets it turn one way only.[^1]
- In the free direction the pawl slides over the teeth. In the other direction it catches against the steep face.[^2]
- A ratchet can slip back a little before it catches. Closer tooth spacing reduces the maximum backward travel.[^3]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Cardboard ratchet* and revise the trial heading.

- **v2.0** — Add an optional household-parts build, *Cap and toothpick ratchet*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build.

- **v1.1** — Replace inaccessible sources for *Cardboard ratchet* and update the supporting notes.

- **v1.1** — Rewrite the cardboard circle steps and test order, and add checked-science sources.

- **v1.0** — Introduce *Cardboard ratchet* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "ratchet wheel prevents backward motion at tooth boundaries" Fetched 2026-12-20.

[^2]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "the pawl will gently slide over the teeth" Fetched 2026-12-20.

[^3]: Strength Analysis of Scissor Lift Developed for Household Applications, Gnanabharathi Ganesan, Kaunas University of Technology, §3.8, p. 38. <https://epubl.ktu.edu/object/elaba:22903855/>. "maximum distance equal to the spacing between the teeth" Fetched 2026-12-20.
