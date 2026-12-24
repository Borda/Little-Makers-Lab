# 🔦 Mixing coloured light

Compare red alone, green alone and both lights at one pencil dot on white paper. Keep both torches, their film and the room light fixed. The child stops a light with a palm, because pressing a switch would move the torch. The paint-mixing card changes how a material absorbs light. This card adds two beams.

## 🔎 Evidence and setup

White paper scatters light from both beams towards the observer. The hue at the dot depends on the film and on the relative brightness of the torches. If one light wins, move that torch back. If the patches look almost white, the film lets too much white light through and a second layer helps. Two pieces of 10 × 20 cm film give one square for each torch and one spare. Clean coloured wrappers of the same size also work if they transmit a clear colour.

Tape an A4 sheet to the wall so that it stands on the table. The dot is 4 cm above the table, the height of a lens on its folded cloth. Adjust the folds for torches of another diameter. Each lens is 20 cm from the paper. Phones are not listed, because their light leaves the back of the case and they cannot lie flat and shine at a wall.

A child of 7 or older can cut, wrap, tape and aim. An adult dims the room and keeps the way through it visible. A younger child can cover the lights and call out the colours. Never look into a torch or shine it at anyone, and stop if a light dazzles or a torch gets warm. Estimated cost is CZK 0–40 for film scraps and tape with borrowed torches.

The pencil in the first challenge blocks each beam in a different place, so the paper beside the dot shows one red and one green shadow. Close to the paper the two can meet in a dark strip. The second challenge doubles the distance of one torch, which weakens its share of the light at the dot.

## 📐 Geometry

The [model](scripts/mixing_lights.py) places two lenses 20 cm from an A4 sheet and 18 cm apart. `make model mixing-lights` confirmed that both torches rest on 2 cm pads, that both patches fit on the paper with a nominal 3.6 cm overlap along the line between their centres and that the dot lies inside both. A 10 cm square of film folds back 3 cm along a 4 cm lens and one turn of tape holds its edge. The opening shows the red light only, so the result stays open. The patch size of a real torch, the hue at the dot, the print and family trials remain pending.

## 🔬 Checked science

- White paper sends light of both colours from the same spot to the eyes, and the result is their sum.[^1]
- Red and green light together make the brain perceive yellow. The card says "often yellow", because the hue depends on the film and the brightness. Magnifying a white spot on a screen shows only red, green and blue.[^2]
- An object that blocks one of the coloured lights leaves a shadow in the colour of the light that still arrives. The source uses three lights, the card two.[^3]
- The child must not look into a torch or shine it into eyes.[^4] The low-power, diffuse torch is a design choice.

## 📝 Changelog

- **v3.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v3.0** — Add a simpler start and a link to *Star colours*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Mixing coloured light* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Mixing coloured light* and update the supporting notes.
- **v1.1** — Add checked-science sources on additive colour mixing and blue light.
- **v1.0** — Introduce *Mixing coloured light* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Color Mixing by Addition, Ohio University. <https://people.ohio.edu/elster/psc1051/c9d/chap9b.html>. "fall on a piece of paper. Since both lights enter your eye together, they add to each other." Fetched 2026-12-24.

[^2]: Colours of light, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/47-colours-of-light>. "red and green lights are used to make our brain perceive the image as yellow" Fetched 2026-12-23.

[^3]: Coloured Shadows, Science World. <https://www.scienceworld.ca/resource/coloured-shadows/>. "If you block two of the three lights, you get a shadow of the third color." Fetched 2026-12-23.

[^4]: Light, lighting and screens, Federal Office of Public Health FOPH (Switzerland). <https://www.bag.admin.ch/en/light-lighting-and-screens>. "You should never look directly into the light beam of an LED flashlight when it's close to you." Fetched 2026-12-23.
