# 🦉 Food web made of string

Build a four-card example of feeding relationships, then predict which paths from grass to owl remain after removing a card. Unlike the bird beaks trial, the strings show who can obtain energy from whom.

## 🧪 Family trial

Use scrap paper, 60 cm of yarn or string, tape and borrowed scissors and a pencil. Allow about 25 minutes at an indoor table, with a grown-up helping cut the strings and arrowheads. Keep strings on the table and stop to untangle them. Estimated consumables cost is under CZK 10 using household scraps. Prices and stock are unverified.

Draw the four cards using the opening diagram as a reference. Tape a small paper arrowhead onto each string at the eater's end. Have the child predict and record distinct paths from grass to owl in three configurations. For each removal, also remove the connections to that card. Return the mouse and its links before removing the grass, and keep the other cards and connections in place.

## 📐 Geometry

The [model](scripts/food_web.py) builds the card-and-string setup from its [centimetre dimensions](dimensions.yaml). It checks that each string attaches within both cards and that the five strands total 34.62 cm within the 60 cm allowance. The cards measured 5 × 5 cm each. The graph gives three routes in the full web, one without the mouse and zero without the grass. These counts describe the model. Time to complete, physical assembly and child interpretation are pending.

## 📚 Sources

- [Lawrence Hall of Science SEPUP, Ecological Interactions](https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf#page=14) explains the direction of food-web arrows and shows these example relationships. The card turns part of that diagram into movable parts. The five links represent specific examples of feeding, including grass seeds eaten by mice. Real animals may have additional foods and predators. Removing a card tests paths in this model, and a count does not predict population change.

## 📝 Changelog

- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Food web made of string* with Czech and English instructions, printable illustrations and a 3D assembly model.
