# 🎒 Rucksack reflector

A child aged 4–12 sits 2 m from a rucksack and shines a torch at its reflector from three places: the cheek, the shoulder and an outstretched arm. A white paper beside the reflector shows what an ordinary surface does in the same light. The child does every step. An adult cuts the string and clears the floor beforehand and stays in the dim room.

## 🧪 Family trial

Supplies: a rucksack with a retroreflective patch and a jumper inside, or a clip-on bicycle reflector on any bag, a chair with a back, an 8 × 8 cm white paper, sticky tape, 2 m of string, an ordinary torch, a pencil and a tape measure. The tape measure serves the string and the 7–9 challenge.

1. Stand the chair in a clear space, away from stairs. Fill the bag with the jumper so it keeps its shape and push it against the chair back with the reflector facing the room.
2. Tape the paper beside the reflector without covering it.
3. Tape one end of the string to the floor by the front chair leg, stretch it straight out and stick a tape mark at the other end. Put the string away so nobody trips.
4. Draw three guesses in the table. A big sun means the reflector shines more than the paper, a small sun the same and a ring less.
5. Turn off the light but keep enough to see the floor. Sit on the mark facing the bag. Hold the torch at the cheek beside the eye with its lens forward and light the reflector and the paper.
6. Keep the head still. Repeat with the torch at the shoulder and with the arm stretched out sideways. Draw a mark after each place. The light on the paper shows that the aim is right.

**Fair test and its limits.** The place of the torch is the planned change. The seat, bag, reflector and torch stay the same. The paper gives a reference in the same light, so the child compares two things side by side and needs no number. Moving the torch sideways also changes its distance to the patch, by at most 4% in the model. It also changes the angle at which the light arrives. Different reflectors, torches and rooms can give different marks. The reflector may match the paper already at the shoulder.

**Safety.** Use an ordinary torch, never a laser, and never shine into eyes. Clear the floor before dimming the room and keep enough light to see it. Turn the light on before straightening a bag that has slipped.

**Estimated budget.** CZK 0–20 for tape, paper and string. The bag, chair and torch are the family's own. Current prices are unverified.

## 📐 Geometry and proof

The [model](scripts/backpack_reflector.py) reads [centimetres](dimensions.yaml). It stands the bag on a chair with a 45 cm seat and places the patch and the paper on the pocket. Running `make model backpack-reflector` measured:

- The 8 × 5 cm patch and the 8 × 8 cm paper lie 2.5 cm apart on the flat front of the pocket. Their centres are 61 cm above the floor and the seated child's eyes 58 cm.
- The torch lens at the cheek is 200.3 cm from the patch and 2.5° from the line of sight.
- At the shoulder it is 201.9 cm away and 7.2° from the line of sight.
- At an outstretched arm it is 208.5 cm away and 16.1° from the line of sight.

The hand places are estimates for a child. A shorter arm gives a smaller angle. The model does not predict brightness. The standalone Czech illustrated and vector editions were proofed on screen at A4. Physical brightness, printing and a child-led trial remain pending.

## 🔬 Checked science

- A corner reflector made of three mirrors at 90° sends light back toward its source whatever the angle it arrives from.[^1] Retroreflective fabric uses tiny beads and sends most of the light straight back.[^3] The card says "mostly", because some of the light spreads. That is why the eye beside the torch still sees it.
- The reflector looks brighter to an observer near the light source. A driver sits close enough to the vehicle's headlights to see some of the returned light.[^2] Road signs use the same material,[^3] so the card sends the child to look for them from the car.
- White paper scatters light in many directions, so it can be seen from any angle.[^4]
- The [Texas Transportation Institute report on retroreflective signs](https://library.ctr.utexas.edu/hostedpdfs/tti/0-6408-1.pdf) explains how the angle between the headlight beam and the driver’s line of sight affects brightness (chapter 2, PDF page 13).

## 📝 Changelog

- **v3.1** — Redraw the walkthrough.

- **v3.0** — Add a simpler start and a link to *Cardboard periscope*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.

- **v2.0** — Add family play and discovery tasks to *Rucksack reflector* and revise the trial instructions.

- Cite retroreflection near vehicle headlights.

- **v1.2** — Replace inaccessible sources for *Rucksack reflector* and update the supporting notes.

- **v1.2** — Clarify that a driver sees the reflector from the car, and add checked-science sources.

- **v1.1** — Shorten the English text to fit the printable layout.

- **v1.0** — Introduce *Rucksack reflector* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Retroreflector, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/retroreflector/>. "Demonstrates that three mutually perpendicular mirrors reflect light directly back toward its source regardless of incident angle." Fetched 2026-12-15.

[^3]: Winter Reflector, Science World. <https://www.scienceworld.ca/resource/winter-reflector/>. "Retro-reflective material contains tiny beads of glass or other transparent material, which reflect most light directly back towards the light source" Fetched 2026-12-23.

[^2]: Research on Traffic Sign Retroreflective Sheeting Performance: A Synthesis of Practice, Minnesota Department of Transportation, "Basic Retroreflectivity Science". <https://rosap.ntl.bts.gov/view/dot/56868>. "If an observer is located close to the light source (such as a driver located behind a vehicle’s headlights)" Fetched 2026-12-16.

[^4]: College Physics 2e, 25.2 The Law of Reflection, OpenStax. <https://openstax.org/books/college-physics-2e/pages/25-2-the-law-of-reflection>. "Diffused light is what allows us to see a sheet of paper from any angle" Fetched 2026-12-23.
