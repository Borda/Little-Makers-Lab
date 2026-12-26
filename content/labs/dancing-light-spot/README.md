# 💡 Dancing light spot

## 🔍 Trial design

An LED torch lies on the table 40 cm from a pale wall and shines along it. The child stands a foil card in the beam at a slant, 28 cm from the lens. The light turns towards the wall, away from the child, and makes a spot that follows every tilt. The first task is to stroke a teddy with it. Then the child wraps a second card in foil that was crumpled and opened again, and puts it in the same light. Only the surface of the foil changes. One dot for the guess and one after each go answer which card lights more places, so nobody has to read or measure.

Both cards are 10 × 10 cm. Each piece of foil is 20 × 20 cm and folds about 5 cm behind the card. Crumpled foil shrinks to about 17 cm, which still leaves 3.5 cm on each side and holds without tape. An adult cuts the parts and wraps the smooth card in advance, because small wrinkles spread the spot. A plastic mirror replaces the smooth card when the foil spot is too faint.

The room is dim, not dark, so the child can still see the pencil and the floor. The torch is taped down because it would roll. No laser, no sunlight and no light in the eyes. Everything comes from home. Estimated consumables CZK 0–10. The preparation takes about 5 minutes, the first spot about 4, the crumpled card about 3, the two goes about 4 and one challenge about 4.

A physical trial must confirm that the spot of hand-smoothed foil is bright and small enough with a common torch, and that a child of four finds it within a minute.

## 📐 Geometry

Run `make model dancing-light-spot` from the repository root. The model reflects the middle ray of the torch by the law of reflection. A card leaning back 5° and turned 37° sends it to the teddy. With a mug 9 cm high behind the card, a foot 1 cm from the mug puts the spot about 8 cm high and a foot 3 cm from it about 21 cm high. From 60 cm the spot stands about 30 cm high. These heights assume a card turned halfway between the torch and the wall. The model does not calculate the brightness or the width of the patch.

## 🔬 Checked science

- A mirror, whose surface is very smooth, reflects parallel rays in only one direction.[^1] Simplified: kitchen foil is less smooth than a mirror and the torch beam widens, so the card says "nearly one direction".
- On an uneven surface the light meets each part at a different angle, so it leaves in many directions.[^2] The faces of the crumpled foil do this on a scale the child can see.
- Tilting the card moves the spot because the angle of reflection equals the angle of incidence.[^3] The model uses this law.
- A rippled lake is shiny but uneven, so it spreads the reflection of the Moon.[^4]
- Unable to verify: no allowed source was found that describes this test with kitchen foil itself.

## 📝 Changelog

- **v1.2** — Move the two foil cards closer together and bring them closer in the opening picture.
- **v1.1** — Redraw the test pictures and the walkthrough.
- **v1.0** — Introduce *Dancing light spot* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [OpenStax, College Physics 2e, 25.2 The Law of Reflection](https://openstax.org/books/college-physics-2e/pages/25-2-the-law-of-reflection): "A mirror illuminated by many parallel rays reflects them in only one direction, since its surface is very smooth." Fetched 2026-12-24.

[^2]: [OpenStax, College Physics 2e, 25.2 The Law of Reflection](https://openstax.org/books/college-physics-2e/pages/25-2-the-law-of-reflection): "Since the light strikes different parts of the surface at different angles, it is reflected in many different directions, or diffused." Fetched 2026-12-24.

[^3]: [OpenStax, College Physics 2e, 25.2 The Law of Reflection](https://openstax.org/books/college-physics-2e/pages/25-2-the-law-of-reflection): "The angle of reflection equals the angle of incidence." Fetched 2026-12-24.

[^4]: [OpenStax, College Physics 2e, 25.2 The Law of Reflection](https://openstax.org/books/college-physics-2e/pages/25-2-the-law-of-reflection): "Moonlight is spread out when it is reflected by the lake, since the surface is shiny but uneven." Fetched 2026-12-24.
