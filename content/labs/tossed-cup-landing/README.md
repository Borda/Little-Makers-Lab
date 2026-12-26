# 🥤 Tumbling Cup

## 🔍 Trial design

Three cups start three rows on a carpet: one stands, one lies on its side and one is upside down. The child sits a soft toy by the row that should grow longest. Then the child takes the other seven cups to a place 1 m away, tosses them one by one and carries each to its row just as it landed. The rows show the result without reading or counting. One dot for each cup in the table keeps it for a second game.

The cups are equal, light and tapered, about 9 cm high. A drop from the palm without a tumble would keep the starting position, so the card asks for a toss to eye height with a tumble, and the adult box asks for a new toss when the cup did not turn over. A cup that leans on something is tossed again too. The distance of 1 m keeps a rolling cup away from the rows.

From the tilt limits below, a cup that meets the carpet at a random tilt would stay on its base in about 1 of 13 tosses and on its rim in about 1 of 8. That estimate leaves out bounce, roll and the hand, so it is a design guess and not a measurement. Seven tosses are few and another row can win. The card therefore explains the tilt and names no winner. A physical trial must confirm the toss, the carpet and the result with a four-year-old.

The clay ball serves only the challenge for ages 10–12. It fits into a small mouth, so the supplies tell the family to keep it away from younger children. It moves the balance point down, so the cup should rock back from a larger tilt. The size of the change in ten tosses is untested. Estimated materials CZK 20–40, and the cups can be used again. Setting up and guessing takes about 4 minutes, seven tosses about 7 and the dots about 2.

## 📐 Geometry

Run `make model tossed-cup-landing` from the repository root. The model rested one cup in each of the three ways and checked its contact with the carpet. For a cup 9 cm high with a rim 8 cm and a base 5.5 cm wide the balance point lies 4.3 cm above the base. A standing cup falls after a tilt of about 32°, an upside-down one after about 41°. One row can hold all the tossed cups in 69 cm, and the tossing place is 1 m from the middle row. The model does not simulate tossing, bouncing or rolling.

## 🔬 Checked science

- A box tilted a little rocks back to its first position.[^1] A box tilted too far rolls over.[^2] The card uses the same rule for a cup and a bottle, which the page does not name.
- The limit is reached when the balance point is no longer above the base.[^3]
- The possible results of a chance test need not come up equally often.[^4] The page does not name cups.
- Which row of cups grows longest: `unable to verify`. The child finds out.
- The effect of the clay on the number of standing cups: `unable to verify`. The challenge asks for a guess and a test.

## 📝 Changelog

- **v1.2** — Move the teddy closer and bring the cups closer in the opening picture.
- **v1.1** — Redraw the walkthrough.
- **v1.0** — Introduce *Tumbling Cup* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [OpenStax, University Physics Volume 1, section 12.1](https://openstax.org/books/university-physics-volume-1/pages/12-1-conditions-for-static-equilibrium): "As long as the center of gravity of the box remains over the base of support, gravitational torque rotates the box back toward its original position". Fetched 2026-12-24.

[^2]: The same page: "When the center of gravity moves outside of the base of support, gravitational torque rotates the box in the opposite direction, and the box rolls over." Fetched 2026-12-24.

[^3]: [OpenStax, College Physics 2e, section 9.3](https://openstax.org/books/college-physics-2e/pages/9-3-stability): "The critical point is reached when the cg is no longer above the base of support." Fetched 2026-12-24.

[^4]: [OpenStax, Introductory Statistics 2e, section 3.1](https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology): "It is important to realize that in many situations, the outcomes are not equally likely." Fetched 2026-12-24.
