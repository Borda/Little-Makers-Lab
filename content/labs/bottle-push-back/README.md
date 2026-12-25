# 🍼 Stubborn bottle

## 🔍 Trial design

The child pushes two empty closed bottles under water with both palms, a 500 ml bottle first and a 1500 ml bottle second, and feels how hard each one pushes back. One dot marks the bottle that pushes harder and the child repeats the pair once, so the test needs no reading and no measuring. The jump after letting go is the fun part. It is not compared, because its height may not follow the size of the bottle.

The tub stands on the ground, so a small child can lean on the bottle from above. With water 16 cm deep, the big bottle fits below the surface with about 5 cm to spare. A bath with the same depth works too. The palms lie on the two ends of the bottle, which keeps it from rolling away.

The three challenges stay with the felt push. A bottle pushed only halfway under shoves less water aside than a bottle fully under. Two mugs of 250 ml make the big bottle lie deeper, so less of it sticks out. About four such mugs leave about 500 ml of air in the big bottle, which then pushes about as hard as the small one.

The bottles, the tub, the towel and the mug come from home. Estimated consumables CZK 0–10. Preparing and guessing takes about 3 minutes, the four pushes about 5 and the challenge about 7. A physical trial must confirm that children aged 4–6 can push the big bottle fully under.

## 📐 Geometry

Run `make model bottle-push-back` from the repository root. The model checks the room at the ends of both bottles, the water above and below each one when it is pushed under and the distance from the raised water to the rim. The calculated push is about 4.7 N for the small bottle and 14.3 N for the big one. The model stops if the big bottle does not push at least 2.5 times as hard. The tub measures 50 × 36 cm inside and 25 cm in height.

## 🔬 Checked science

- The water below a bottle pushes up harder than the water above it pushes down.[^1] The card names and draws only the push from below.
- The push upward equals the weight of the water that the bottle shoves aside, so a big bottle fully under water is lifted harder.[^2]
- When the upward push is greater than the weight of the bottle, the bottle moves up after the child lets go.[^3]
- Shape decides how much water a boat shoves aside and how hard the water lifts it. The same holds for steel ships.[^4]

## 📝 Changelog

- **v1.1** — Clarify the supplies. Redraw the test pictures, the opening picture and the walkthrough.
- **v1.0** — Introduce *Stubborn bottle* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [OpenStax, University Physics Volume 1, 14.4](https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy): "the upward force on the bottom of an object in a fluid is greater than the downward force on top of the object." Fetched 2026-12-24.

[^2]: [OpenStax, University Physics Volume 1, 14.4](https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy): "The buoyant force on an object equals the weight of the fluid it displaces." Fetched 2026-12-24.

[^3]: [OpenStax, University Physics Volume 1, 14.4](https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy): "If the buoyant force is greater than the object’s weight, the net force on the object is upward." Fetched 2026-12-24.

[^4]: [OpenStax, University Physics Volume 1, 14.4](https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy): "the clay boat displaces more water than the lump and experiences a greater buoyant force, even though its mass is the same. The same is true of steel ships." Fetched 2026-12-24.
