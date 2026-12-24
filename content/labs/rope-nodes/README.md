# 🪢 Waves on a rope

Ages 7–12, about 25 minutes, outdoors or in a hall. An adult ties one knot and holds the free end there while the child ties the ribbon. The child does the rest. Does the same rope settle into one arc, two arcs or three arcs depending only on how fast the hand wiggles? The child ties a ribbon at the middle of the free rope, wiggles one end at three speeds and counts the arcs. Where the rope hardly moves the ribbon hardly moves either. The [spring wave](../spring-wave/README.md) sends a single travelling pulse and follows one marked coil. Here the pulse is reflected by the post and the child finds the steady pattern that appears at certain speeds only. The [resonance box](../resonance-box/README.md) shows resonance with a sounding board. This lab lets the child see the resonance in the moving rope itself. The [tray breakwater](../tray-breakwater/README.md) goes on with waves in water.

## 🧪 Family trial

No family trial has been run. Use a flat, smooth surface that is dry and free of walkers, such as a school hall or a quiet paved yard. Provide a skipping rope or 3 m of rope, a 25 cm ribbon or strip of cloth, a 40 cm strip of tape or a piece of chalk, and a post that reaches above the child's waist and does not move. A railing post away from stairs works too. A bench leg is too short.

1. The child shows the waist height at the post. An adult wraps the rope once round the post there and ties it firmly. About 40 cm of rope goes into the turn and knot, leaving about 260 cm free.
2. The adult holds the free end at the knot. The child pulls the fold until both halves are straight. The fold is the middle of the free rope.
3. The child ties the ribbon at the fold with two knots and lets the rope hang.
4. The child holds the free end in front at waist height and steps back until the rope is straight. The child keeps both feet still, puts the end down and sticks the tape in front of the toes with both hands. This marks the standing position for every run.
5. Predict the arcs and the speed at which the ribbon almost stands still. Move the hand about 20 cm from side to side slowly, keep the speed while counting to ten and count the arcs from the post to the hand. Repeat from the same place faster, and faster still.
6. Challenges: find the speed with the still ribbon again and keep it to twenty, then move the ribbon to a third of the free rope and guess how many arcs leave it still.

A younger helper stands aside and calls out when the ribbon hardly moves.

Keep the post, rope, ribbon, standing place, height and width of the hand movement the same in every row. Only the speed of the hand changes. Stop and rest if the arm tires, then repeat each speed before drawing conclusions. The three speeds are the child's own choice, so a family may find other arc counts than one, two and three.

**Why it works.** A wiggle at the hand sends a wave along the rope. The post reflects it back upside down. The rope is a string fixed at the post and driven at the hand. At certain speeds the returning wave arrives in step with the new one, so the rope settles into a steady pattern of arcs with still points, nodes, in between. For n arcs over a free length L the nodes lie at multiples of L / n from the post, and the hand speed needed grows in step with n. See Halliday, Resnick and Walker, *Fundamentals of Physics*, on standing waves on a stretched string, and Fletcher and Rossing, *The Physics of Musical Instruments*, on vibrating strings. The card states the cause and calls the nodes still places, because the Czech word for a node also means a knot. The speed needed for each arc count depends on how tight the rope is and on its mass per metre, so it needs a physical trial. The hand speeds are not measured in this lab.

**Design estimate, not a measurement.** For a 260 cm rope the speed of a wave along it is the square root of the tension divided by the mass per metre, and the first pattern needs the hand to move once per time the wave runs there and back. Two arcs need twice that rate and three arcs three times. This is why the card names three growing speeds. It is not tested here, and a sagging, stretchy or slack rope changes the result.

**Safety.** Only a post that cannot topple is used. An adult ties the knot. Never wrap the rope round a hand, wrist or neck. Keep a lane of two big steps on each side of the rope free of walkers and stop when anyone comes near. Test away from stairs and roads. Untie the rope after the test and keep toddlers away from cords, following the Consumer Product Safety Commission guidance on strings and straps. Stop in wet weather or on a slippery surface. No fire, no water.

**Estimated budget.** Allow about CZK 0–50 for a ribbon and tape. Borrow the skipping rope and use an existing fixed post or bench. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/rope_nodes.py) reads [centimetres](dimensions.yaml). Running `make model rope-nodes` measured the following.

| Measure                                  | Value                                        |
| ---------------------------------------- | -------------------------------------------- |
| Rope length                              | 300 cm                                       |
| Rope used for the turn and knot          | 40 cm (turn round the 8 cm post is 32 cm)    |
| Free rope from the post face to the hand | 260 cm                                       |
| Height of rope and handle above ground   | 70 cm                                        |
| Ribbon position along the free rope      | 130 cm from the post, the middle             |
| Ribbon length and lowest point           | 25 cm, two 10 cm tails, 59.9 cm above ground |
| Toe mark from the post face              | 280 cm to its centre, toes 282.5 cm          |
| Toes behind the rope end                 | 22.5 cm                                      |
| Side-to-side movement of the hand        | 20 cm, a design choice                       |
| Swing allowance and free lane            | 40 cm each side, 100 cm each side            |

Fit checks for a standing pattern with n arcs, using the amplitude proportional to |sin(n π x / L)|:

| Arcs | Ribbon at the middle (share of maximum swing) | Third of the rope (share of maximum swing) | Nodes from the post (cm) |
| ---- | --------------------------------------------- | ------------------------------------------ | ------------------------ |
| 1    | 1.00                                          | 0.87                                       | none                     |
| 2    | 0.00                                          | 0.87                                       | 130.0                    |
| 3    | 1.00                                          | 0.00                                       | 86.7 and 173.3           |

So the middle ribbon should stay at a node for two arcs only, and a ribbon tied a third of the way along should stay at a node for three arcs only. The checks establish static fit and the ideal node positions. A real rope is not a perfect string. Whether a child can reach each pattern by hand, how the sag and friction of the rope alter it, and the speeds needed need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- A wave comes back from a fixed end upside down, which the card shows with the bump on the other side of the rope.[^8]
- A wave that meets a fixed end comes back as a second wave travelling the other way, and two identical waves moving in opposite directions make a standing wave.[^1][^2] The source shows a plucked string, not a hand-driven skipping rope, so the post as the fixed end is the card's model.
- The fixed end of a string is a node.[^3] The card's ribbon-at-the-middle trial relies on the same idea.
- Nodes are points where the rope never moves, with an arc between each pair.[^4] The card calls the arcs "arcs" instead of antinodes.
- The pattern appears only at a proper frequency, which is why the card asks for three speeds.[^5] The source example is a rod, so the rope case is the same idea in a simpler picture.
- Stringed instruments make the same standing waves, which is why a guitar string is named on the card.[^6]
- Keep the rope away from necks and toddlers: supported only in general. The source below names unsecured cords and ropes round a baby or toddler's neck.[^7] The card's "never wrap it round a hand" part is a design choice with no source.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Breakwater in a plastic basin*. Set the suggested age to 7–12 instead of 6–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Waves on a rope* and revise the trial instructions.
- **v1.1** — Mark the standing position after tying and straightening the rope.
- **v1.0** — Introduce *Waves on a rope* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^8]: 16.5 Interference of Waves, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-5-interference-of-waves>. "The reflection at a fixed boundary is inverted." Fetched 2026-12-23.

[^1]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "When two identical waves are moving in opposite directions, the resultant wave is a standing wave." Fetched 2026-12-15.

[^2]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "When the string is plucked, pulses travel along the string in opposite directions." Fetched 2026-12-15.

[^3]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "The ends of the strings are fixed in place, so nodes appear at the ends of the strings" Fetched 2026-12-15.

[^4]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "the resultant wave always equals zero at these points, no matter what the time is. These points are known as fixed points (nodes)." Fetched 2026-12-15.

[^5]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "Given the proper frequency, the rod can be driven into resonance with a wavelength equal to length of the rod, with nodes at each end." Fetched 2026-12-15.

[^6]: 16.6 Standing Waves and Resonance, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance>. "A common example of standing waves are the waves produced by stringed musical instruments." Fetched 2026-12-15.

[^7]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Unsecured blind and curtain ropes can quickly wrap themselves round a baby or toddler's neck." Fetched 2026-12-15.
