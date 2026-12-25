# 🦉 Food web made of string

Button four cards on a box lid, join them with arrow loops, then predict which paths from grass to owl remain after removing a card. Unlike the bird beaks trial, the strings show who can obtain energy from whom.

## 🧪 Family trial

The activity suits ages 7 to 12. An adult pierces four marks in the lid with a skewer. The child marks, cuts, ties, tapes, hooks and traces everything else. Use a box lid of at least 28 × 20 cm, a sheet of A4 card, a sheet of paper for notes, four split pins 25 mm long, a drinking straw narrower than the pin heads, 1.5 m of string, tape, pencils, a ruler and safety scissors. Allow 35 to 65 minutes at an indoor table. Estimated consumables cost is under CZK 50 with a reused lid. Prices and stock are unverified.

A slice of straw 8 mm long sits on each pin between its head and the lid, so the pin legs hold it firmly and the loops have a neck to rest on. Each card has a slit 1 cm from the edge that faces the middle of the lid. It buttons over the pin head and comes off again. The pictures lie outside the strings, so no string crosses a drawing. Each loop is one string of 26 cm, folded in half and tied with one knot 10 cm from the fold. All five pairs of joined pins are about 8 cm apart, so any loop fits any pair. The knot goes to the food and the arrow to the eater.

Have the child predict and record distinct paths from grass to owl in three configurations. A card comes off only after its loops, so each removal also takes away the strings that touch that card. Return the mouse and its three loops before removing the grass. The web can be kept, shown and rebuilt with other animals.

## 📐 Geometry

The [model](scripts/food_web.py) builds the web from its [centimetre dimensions](dimensions.yaml). The joined pins are 8.00 to 8.06 cm apart. A loop tied 10 cm from its fold keeps 0.74 cm of slack and widens enough to pass over a pin head 9 mm across. Three loops of 1.6 mm string fit under the head. The cards stay 1 cm inside the edge of a 28 × 20 cm lid and never overlap. About 1.5 cm of each pin remains below the lid to open. The graph gives three routes in the full web, one without the mouse and zero without the grass. Removing one string leaves one route when it is grass to grasshopper or mouse to owl, and two routes for each of the other three. These counts describe the model.

No earlier prototype was recorded. The strength of the lid, the hold of the tape, the knots tied by a seven-year-old, the time to complete and the child's interpretation need a physical trial.

## 📚 Sources

- [Lawrence Hall of Science SEPUP, Ecological Interactions](https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf#page=14) explains the direction of food-web arrows and shows these example relationships. The card turns part of that diagram into movable parts. The five links represent specific examples of feeding, including grass seeds eaten by mice. Real animals may have additional foods and predators. Removing a card tests paths in this model, and a count does not predict population change.

## 🔬 Checked science

- In a food web an arrow points from the thing that is eaten to the thing that eats it.[^1]
- An owl eats mice, and mice eat seeds and insects.[^2] A burrowing owl eats rodents and large insects.[^4] The page does not name grasshoppers, so that link is an example of a large insect and the counts apply to the model and not to a real field.
- A web gives a fuller picture than a single chain, which is why the owl has several paths from the grass.[^3] The source gives no rule that another path always remains, so the card's remaining path describes the model only. That grass feeds both the mouse and the grasshopper is likewise the example built into the web.

## 📝 Changelog

- **v5.0** — Turn *Food web made of string* into a board on a box lid. Button the cards on posts of straw and split pins and hook on five arrow loops. Add a page of building pictures and two remedies. Set the time to 40–70 minutes.
- **v4.0** — Add a simpler start and a link to *Flower pollen transfer*. Set the suggested age to 7–12 instead of 6–12. Set the time to 40 minutes instead of 25. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *String food web* and revise the trial instructions.
- **v2.0** — Add a worm or fungus challenge showing how the decomposer circle closes, and checked-science sources.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Food web made of string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "Arrows point from the thing that is eaten to the thing that eats it." Fetched 2026-12-15.

[^2]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "owls eat lots of mice and that mice eat seeds and insects" Fetched 2026-12-15.

[^4]: Burrowing owl, Smithsonian's National Zoo and Conservation Biology Institute. <https://nationalzoo.si.edu/animals/burrowing-owl>. "diets includes small birds, reptiles, fish, rodents and large insects" Fetched 2026-12-24.

[^3]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "as a web that provides a more complete picture" Fetched 2026-12-15.
