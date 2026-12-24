# 🚦 Mechanical traffic counter

Ages 10–12, about 60 minutes. Does a long car move the counter further than a short one? The child builds a card wheel with eight teeth, two springy card tongues and a lever with a wedge, then drives toy cars past. Each car pushes the wedge, and the lever moves the wheel. The child predicts the number after four short and after four long cars and reads it at a tick. The [cardboard ratchet](../cardboard-ratchet/README.md) shows why a toothed wheel turns only one way. Here the same idea stores a count. The [traffic lights](../traffic-lights/README.md) card follows a remembered state on paper. This lab keeps one in a wheel.

## 🧪 Family trial

Use an indoor table with a clear run of about 50 cm. Provide a 22 × 18 cm piece of corrugated card about 3 mm thick and some scraps, A4 thin card, a paper circle Ø 60 mm that the adult draws with a compass for a family without a printer, two split pins, a rubber band Ø 4 cm, tape, scissors, a pencil, a 30 cm ruler, an awl for the adult and two matching toy cars about 6 × 3 cm.

1. The child draws the parts from the sheet or from the lengths in the pictures and cuts the thin card. The adult cuts the base, the wheel and the 15 × 10 mm stop, snips the two slits and pierces the holes over spare cardboard.
2. Pin the wheel loosely. Tape down the first tongue with its end against a straight tooth edge. Turn the wheel anticlockwise until it clicks with 0 on the left and draw the tick.
3. Tape the wedge and the second tongue to the lever, pin the lever and hook on the rubber band. The stop sets the rest position: the tongue ends 3 mm below a straight edge.
4. Push the wedge until the wheel clicks and mark that place. The line through the mark and the ruler on the other side of the car set the lane, so any car width works.
5. Guess for every row. Drive the short car past four times and read the number. Turn the wheel on to 0, repeat with the long car and finish with the short car again.

The repeat shows how much two runs of the same setting differ.

**Design choices.**

- The car comes from the side of the lever's pin and drags the wedge along. Its push then turns the lever away from the lane during the whole contact. From the other side the push would press the lever towards the lane and lock it. The model checks this.
- Both tongues stand on their long edge, as in the cardboard ratchet, so they spring aside when a tooth slides past. A strip lying flat would jam.
- The rubber band pulls the lever back to the stop. Card or tape alone gives too little return.
- The wheel is reset by turning it on in the counting direction, so no part has to be lifted.
- Each part keeps its size on the sheet because the wheel, the lever and the lane fit together on the 22 × 18 cm base.

**Safety.** The adult does all cutting of corrugated card and all piercing, and puts the awl away at once. Tape over the pin legs. Keep the pins, the rubber band and the car wheels away from small children.

**Estimated budget.** Allow about CZK 10–20 for two pins, a rubber band, tape and thin card. Reuse a box for the corrugated card and borrow the cars. This is a planning estimate with no purchases or price survey.

## 📐 Geometry

The [model](scripts/traffic_counter.py) reads [centimetres](dimensions.yaml). Running `make model traffic-counter` measured the following. The values describe static fit in plan view.

| Quantity                | Value                                                                  |
| ----------------------- | ---------------------------------------------------------------------- |
| Wheel                   | Ø 6 cm with root Ø 4.8 cm, eight teeth, 3 mm thick                     |
| Contact of the tongue   | 2.45 cm from the wheel centre, up to 2.88 cm at the ends of the stroke |
| Travel for one tooth    | 2.03 cm                                                                |
| Stroke of the tongue    | 2.70 cm, allowed 2.28 to 2.92 cm                                       |
| Lever swing             | 16.5 degrees in total                                                  |
| Tongue at rest          | 0.25 cm below the straight edge                                        |
| Wedge push              | 1.43 cm, allowed 1.21 to 1.55 cm                                       |
| Turning arm of the push | at least 4.28 cm from first touch to full push, at a friction of 0.5   |
| Lane                    | 3.00 cm wide, wheel to car 3.54 cm                                     |
| Lever to wheel          | 0.82 cm                                                                |
| Stop                    | 0.42 cm to the car, 0.58 cm to the pushed wedge                        |
| Rubber band             | stretched to 7.48 cm from about 6.3 cm flat                            |
| Bore                    | 0.023 cm radial clearance around the pin                               |

The lower limit of the stroke is the travel for one tooth plus 0.25 cm, so the tongue drops behind the next edge. The upper limit keeps the tongue on the teeth, so one pass cannot move two of them. The child sets the lane from the pushed wedge, so the car pushes by the same amount. The model treats the lever as rigid. Bending of the card, the pull of the band and friction at the pins need a physical trial.

## 📝 Trial notes

No physical trial has been recorded. Open questions are whether the band returns the lever every time, whether the first tongue alone keeps the wheel on its tooth, how large a gap lets the lever return between two cars and how long the build takes a child.

## 🔬 Checked science

- A ratchet is a device that lets a wheel turn only one way.[^1]
- The pawl slides over the teeth in one direction and blocks the wheel in the other, like the first tongue on the card.[^2]
- A wedge forces two objects apart, as the card wedge moves the lever away from the car.[^3] The source treats a wedge as a thin inclined object. The card wedge is a simplified shape.
- That a turnstile counts people with a ratchet: unable to verify in the allowed source kinds. The card only asks how often a turnstile clicks for one person.
- Pins, a rubber band and car wheels are small objects that children under three can choke on or swallow.[^4]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Bead abacus*. Set the suggested age to 10–12 instead of 7–12. Set the time to 60 minutes instead of 35. Redraw the illustrations in the shared style. Rearrange the picture guide into 10 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Counter wheel and lever* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Traffic counter* and revise the trial instructions.
- **v1.2** — Specify wheel, lever, strip and wedge dimensions and show how the counting mechanism fits.
- **v1.1** — Show digits on the rendered wheel and list the paper circle and numbering in both languages.
- **v1.0** — Introduce *Traffic counter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Mechanisms and machines slides (inclined plane, ratchet), NPTEL course 112103109. <https://archive.nptel.ac.in/content/storage2/courses/112103109/chap2/slides/lec3_slides/slide12.htm>. "A ratchet is a device that allows a wheel to turn in only one direction." Fetched 2026-12-15.

[^2]: Mechanisms and machines slides (inclined plane, ratchet), NPTEL course 112103109. <https://archive.nptel.ac.in/content/storage2/courses/112103109/chap2/slides/lec3_slides/slide12.htm>. "The pawl slides over the teeth of the ratchet in one direction, but blocks the motion of the teeth." Fetched 2026-12-15.

[^3]: 6.3: Wedges, Mechanics Map, Engineering LibreTexts. <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_Map_(Moore_et_al.)/06:_Friction_and_Friction_Applications/6.03:_Wedges>. "A wedge is a thin, inclined-plane-shaped object that is used to force two objects apart." Fetched 2026-12-15.

[^4]: Child Safety: Summary Information for Small Parts, 16 C.F.R. Part 1501, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/Small-Parts-16-C-F-R-Part-1501-English.pdf>. "This regulation prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects." Fetched 2026-12-15.
