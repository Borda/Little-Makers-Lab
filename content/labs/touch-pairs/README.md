# 🧵 Match by touch

Which fabric can you match most often with your fingers? The [Czech outline](../../langs/outline.cs.md) suggests finding fabric pairs inside a bag. Keeping one sample of each pair on the table gives the child a reference to feel. Unlike [Colour draw](../colour-draw/README.md), this game invites the child to search deliberately.

## 🧪 Family trial

1. An adult cuts three clean, seam-free scraps of 8 × 16 cm in different colours beforehand and checks the scraps and the empty paper bag for pins, staples or rough edges. At an indoor table the child folds each scrap into a square. An adult cuts along the fold and puts away the scissors. Stop if anything feels uncomfortable.
2. Keep one square of each kind on the table. Hide all three partners in the paper bag. Draw zero to three dots as a guess for each fabric before playing.
3. Mix before every search. Stroke the square on the table and use the same hand to search without looking. Bring out one piece, compare colours on the table and tally a match. Always return the piece, including a mismatch.
4. Give each fabric three attempts. Leave the row empty when there is no match. Compare the results with the guesses. The challenges repeat the test with the other hand or with a thick sock over the hand.

Fingers can pick up differences in texture as well as thickness and stiffness. The card explains the texture of a towel and a T-shirt. Three very different fabrics may well give three matches out of three each. The sock makes the search harder to guess. Nine searches with these particular scraps cannot establish a general ranking of fabrics or hand sensitivity. The second hand also has the benefit of practice.

An adult makes all cuts in this game.

The estimate of 20 minutes includes preparation. Estimated extra cost is CZK 0 with leftover fabric, a reused bag and an existing sock, ruler, pencil and scissors. No purchases or family trials are recorded.

## 📐 Model

The [model](scripts/touch_pairs.py) adapts the pleated paper bag from [Colour draw](../colour-draw/scripts/colour_draw.py) and gives it a pinked rim, so it reads as a paper bag and not as a box. It shows all six squares before loading the bag. The [dimensions](dimensions.yaml) use illustrative fabric thicknesses and bag dimensions.

Running `make model touch-pairs` verified two 8 × 8 cm squares per 8 × 16 cm strip. The finished meshes rest on the table. Each diagonal measures 11.31 cm and clears the 13 × 13 cm opening. The stack of one jersey, one denim and one terry piece measures 0.08 + 0.14 + 0.42 = 0.64 cm inside a 14 cm tall bag. All nine searches use the same set. A physical trial still needs to check hand room, fabric handling, print legibility and the timing with a child.

## 🔬 Checked science

- The skin has receptors that respond to pressure and touch.[^1] The sentence names the skin in general and one receptor type; it does not say fingertips specifically.
- Light touch has its own receptors, which are plentiful in the fingertips.[^4] The card says only that skin sends messages. That towel loops press on many places while smooth jersey presses more evenly is a plain description of the two surfaces, not a sourced measurement.
- One of the main pathways up the spinal cord is responsible for touch sensations.[^2] Proprioception is the sense of body position.
- Pathways from the body connect the periphery with the brain, so touch signals reach the brain.[^3] Simplified: the page describes the route through the spinal cord and thalamus to the cortex; the card says only that signals reach the brain.

## 📝 Changelog

- **v3.1** — Clarify step 3. Redraw the opening picture and the walkthrough.
- **v3.0** — Add a simpler start and a link to *Fingerprint patterns*. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Match by touch* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Add checked-science sources on skin receptors and touch pathways to the brain.
- **v1.0** — Introduce *Match by touch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 14.1 Sensory Perception, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-1-sensory-perception>. "Also located in the dermis of the skin are lamellated corpuscles, neurons with encapsulated nerve endings that respond to pressure and touch." Fetched 2026-12-24.

[^4]: 14.1 Sensory Perception, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-1-sensory-perception>. "Papillary dermis, especially in the fingertips and lips" is the location its Table 14.1 gives for tactile corpuscles, which sense light touch. Fetched 2026-12-24.

[^2]: 14.2 Central Processing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-2-central-processing>. "The dorsal column system is primarily responsible for touch sensations and proprioception" Fetched 2026-12-24.

[^3]: 14.2 Central Processing, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-2-central-processing>. "The dorsal column system and spinothalamic tract are the major ascending pathways that connect the periphery with the brain." Fetched 2026-12-24.
