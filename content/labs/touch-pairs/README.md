# 🧵 Match by touch

Which fabric can you match most often with your fingers? The [Czech outline](../../langs/outline.cs.md) suggests finding fabric pairs inside a bag. Keeping one sample of each pair on the table gives the child a reference to feel. Unlike [Colour draw](../colour-draw/README.md), this game invites the child to search deliberately.

## 🧪 Family trial

1. Sit at an indoor table. Choose three clean, seam-free scraps in different colours. Check both the scraps and the empty paper bag for pins, staples or rough edges. An adult cuts each strip across the middle and puts away the scissors. Stop if anything feels uncomfortable.
2. Keep one square of each kind on the table. Hide all three partners in a roomy paper bag. Predict a score from zero to three for each fabric before playing.
3. Feel a reference and use the same hand to search without looking. Mix before every search. Bring out one piece, compare colours on the table and tally a match. Always return the piece, including a mismatch.
4. Give each fabric three attempts. Record zero for a row with no matches. Compare the results with the guesses and ask which clues helped. For the other-hand challenge, repeat with the same bag and fabrics.

Fingers can pick up differences in texture as well as thickness and stiffness. The [Society for Neuroscience introduction to touch](https://www.brainfacts.org/thinking-sensing-and-behaving/touch/2020/the-neuroscience-of-touch-and-pain-013020) explains how signals from skin reach the brain. The card connects these signals to the loops on a towel. Nine searches with these particular scraps cannot establish a general ranking of fabrics or hand sensitivity. The second hand also has the benefit of practice.

[Leicestershire Partnership NHS Trust guidance on scissors](https://www.leicspart.nhs.uk/wp-content/uploads/2020/06/435-Let-me-cut-with-scissors-2.pdf#page=2) recommends supervision and putting down scissors before changing activities. An adult makes all cuts in this game.

The estimate of 20 minutes includes preparation. Estimated extra cost is CZK 0 with leftover fabric, a reused bag and an existing ruler, pencil and scissors. No purchases or family trials are recorded.

## 📐 Model

The [model](scripts/touch_pairs.py) adapts the pleated paper bag from [Colour draw](../colour-draw/scripts/colour_draw.py). It shows all six squares before loading the bag. The [dimensions](dimensions.yaml) use illustrative fabric thicknesses and bag dimensions.

Running `make model touch-pairs` verified two 8 × 8 cm squares per 8 × 16 cm strip. The finished meshes rest on the table. Each diagonal measures 11.31 cm and clears the 13 × 13 cm opening. The stack of one jersey, one denim and one terry piece measures 0.08 + 0.14 + 0.42 = 0.64 cm inside a 14 cm tall bag. All nine searches use the same set. A physical trial still needs to check hand room, fabric handling, print legibility and the timing with a child.

## 📝 Changelog

- **v1.0** — Introduce *Match by touch* with Czech and English instructions, printable illustrations and a 3D assembly model.
