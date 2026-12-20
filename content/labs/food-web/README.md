# 🦉 Food web made of string

Build a four-card example of feeding relationships, then predict which paths from grass to owl remain after removing a card. Unlike the bird beaks trial, the strings show who can obtain energy from whom.

## 🧪 Family trial

Use scrap paper, 60 cm of yarn or string, tape and borrowed scissors and a pencil. Allow about 25 minutes at an indoor table, with a grown-up helping cut the strings and arrowheads. Keep strings on the table and stop to untangle them. Estimated consumables cost is under CZK 10 using household scraps. Prices and stock are unverified.

Draw the four cards using the opening diagram as a reference. Tape a small paper arrowhead onto each string at the eater's end. Have the child predict and record distinct paths from grass to owl in three configurations. For each removal, also remove the connections to that card. Return the mouse and its links before removing the grass, and keep the other cards and connections in place.

## 📐 Geometry

The [model](scripts/food_web.py) builds the card-and-string setup from its [centimetre dimensions](dimensions.yaml). It checks that each string attaches within both cards and that the five strands total 34.62 cm within the 60 cm allowance. The cards measured 5 × 5 cm each. The graph gives three routes in the full web, one without the mouse and zero without the grass. These counts describe the model. Time to complete, physical assembly and child interpretation are pending.

## 📚 Sources

- [Lawrence Hall of Science SEPUP, Ecological Interactions](https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf#page=14) explains the direction of food-web arrows and shows these example relationships. The card turns part of that diagram into movable parts. The five links represent specific examples of feeding, including grass seeds eaten by mice. Real animals may have additional foods and predators. Removing a card tests paths in this model, and a count does not predict population change.

## 🔬 Checked science

- In a food web an arrow points from the thing that is eaten to the thing that eats it.[^1]
- An owl eats mice, and mice eat seeds and insects.[^2] The source does not say that owls eat grasshoppers, so that link is an example and the card's counts apply to the model and not to a real field.
- A web gives a fuller picture than a single chain, which is why the owl has several paths from the grass.[^3] The source gives no rule that another path always remains, so the card's "may remain" matches the model only.
- Decomposers get food from dead animals and plants, which closes the circle in the last challenge.[^4]

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *String food web* and revise the trial instructions.
- **v2.0** — Add a worm or fungus challenge showing how the decomposer circle closes, and checked-science sources.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Food web made of string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "Arrows point from the thing that is eaten to the thing that eats it." Fetched 2026-12-15.

[^2]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "owls eat lots of mice and that mice eat seeds and insects" Fetched 2026-12-15.

[^3]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "as a web that provides a more complete picture" Fetched 2026-12-15.

[^4]: Disruptions in Ecosystems student book (PDF page 52), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "Decomposers get food by consuming dead animals and plants." Fetched 2026-12-15.
