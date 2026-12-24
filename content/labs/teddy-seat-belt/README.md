# 🧸 A seat belt for Teddy

How far does a toy passenger end up from the rear wall when the wagon stops? This card compares the passenger’s position relative to the wagon. The [rubber band car](../rubber-band-car/README.md) measures the journey of the vehicle itself.

## 🧪 Family trial

Use a free-rolling toy wagon with an open, smooth bed and a small soft bear that sits upright with room to slide. Turn any handle to the back so that it does not hit first. On a clear, level indoor floor, stick a strip of masking tape 30 cm from a soft cushion and line up the front of the wagon with it. The opening picture shows the wagon with the touching belt. Seat the bear with its back touching the rear wall and its feet pointing towards the cushion.

1. Try the wagon without a belt.
2. Cut a strip of cloth 2 × 16 cm, or 6 cm longer than the bed is wide. Fold 3 cm forwards at each end and tape the ends flat against the inside walls. Keep the strip straight across the bed, 2 cm ahead of the tummy, above the feet.
3. Move both ends back until the strip just touches the tummy. Leave the seated pose unchanged.

Before each run, predict the final gap, reset the wagon, bear and cushion, then use the same gentle push and let go at once. When everything stops, lay the ruler on the top edge of the side wall with zero at the inside of the rear wall. Look from above and read the number level with the bear’s back. Enter zero for contact or a cross for a fall. A cross has no numerical value. Compare each reading with its prediction. The optional extra runs use another toy without a belt and a strip 1 cm ahead of the tummy.

The child cuts, tapes, pushes and measures alone. An adult checks the wheels and the belt.

Hand pushes vary. Repeat the series if the results are close. If the wagon rolls short, move the start closer for the whole series and keep the push gentle. The final gap can miss a forward movement followed by a rebound. Friction or a soft stop might leave all three readings at zero. Record that result too. Then put smooth paper under the bear, push a little harder and repeat the whole series.

## 💡 Evidence and limits

[OpenStax on inertia](https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law) explains why the toy can keep moving as the wagon slows. The cloth can exert a force once it contacts the bear. These trials cannot establish how well a passenger restraint protects a person.

[Health Canada’s toy safety guidance](https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html) informs the checks for loose parts, long cords and supervision. An adult checks the wheels and the taped strip and removes it afterwards. Use it only across the toy’s tummy. Stop for loose parts or an obstructed path. Keep the trial on the floor, away from stairs.

Estimated time is 20 minutes for ages 7–12. Reuse cloth offcuts or ribbon and masking tape, allowing CZK 0–10 for the portion used. Borrow the toys, cushion, scissors and ruler if needed. No purchases or family trials are recorded.

## 📐 Geometry

With the [example dimensions](dimensions.yaml), the [Blender model](scripts/teddy_seat_belt.py) passed `make model teddy-seat-belt`. The unbelted bear’s body and feet touch the deck 3.2 cm above the floor, with zero initial clearance behind its back. Across the 10 cm bed, a 16 cm strip leaves a 3 cm fold at each end. The mesh checks confirmed clearance of 2 cm, 1 cm and 0 cm at the tummy, room above the feet and space to tape each fold. The saved model shows the touching position. The cushion stands 30 cm ahead of the front wall, as at the start of a ride. Motion, tape adhesion, physical fit and child usability remain untested.

## 🔬 Checked science

- Teddy keeps moving when the wagon stops because an object resists any change in its motion (inertia).[^1]
- Friction with the wagon bed slows the sliding teddy, so he stops even without a belt.[^4]
- A seat belt lowers the risk of dying in a crash, which is why we buckle up in a car.[^2] The card shows only that a strap shortens the toy's shift. The source gives the effect of real belts on people, and it says "up to 50%".
- Small parts are a choking risk for children under 3, so the card keeps loose parts away from toddlers.[^3]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *A baffle in a tank*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *A seat belt for Teddy* and revise the trial instructions.
- **v1.1** — Add checked-science sources and reword the wagon steps and reason.
- **v1.0** — Reuse shared 3D helpers for length checks and bounding-box measurements after modifiers.
- **v1.0** — Introduce *A seat belt for Teddy* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, §5.2 Newton’s First Law, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law>. “inertia, the ability of an object to resist changes in its motion” Fetched 2026-12-20.

[^4]: University Physics Volume 1, §5.2 Newton’s First Law, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law>. “An object sliding across a table or floor slows down due to the net force of friction acting on the object.” Fetched 2026-12-23.

[^2]: Road traffic injuries, World Health Organization. <https://www.who.int/news-room/fact-sheets/detail/road-traffic-injuries>. "Wearing a seat-belt can reduce the risk of death among vehicle occupants by up to 50%." Fetched 2026-12-15.

[^3]: Toy safety tips, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/toy-safety-tips.html>. "Don't give toys with small parts or accessories to children under 3 years old." (WebFetch only) Fetched 2026-12-15.
