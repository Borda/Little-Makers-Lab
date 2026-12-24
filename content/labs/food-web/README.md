# 🦉 Food web made of string

Build a four-card example of feeding relationships, then predict which paths from grass to owl remain after removing a card. Unlike the bird beaks trial, the strings show who can obtain energy from whom.

## 🧪 Family trial

The activity suits ages 7 to 12. The child cuts, tapes, lays and traces everything alone. Use two sheets of paper, about 50 cm of string, tape, a pencil, a ruler and safety scissors. Allow about 40 minutes at an indoor table. Keep strings on the table and stop to untangle them. Estimated consumables cost is under CZK 10 using household scraps. Prices and stock are unverified.

Cut four cards and draw the animals and grass on them. Cut five strings of 8 cm and tape a paper triangle with 2 cm sides to one end of each. The strings are only laid on the cards, never taped down, so a card and its strings lift away and return in seconds. About 1 cm of string rests on each card, so the strings set the gaps between the cards. Have the child predict and record distinct paths from grass to owl in three configurations. For each removal, also remove the strings that touch that card. Return the mouse and its three strings before removing the grass.

## 📐 Geometry

The [model](scripts/food_web.py) builds the card-and-string setup from its [centimetre dimensions](dimensions.yaml). It checks that each string rests on both cards and that all five gaps suit an 8 cm string. The strings measured 7.62 to 7.82 cm along their paths. The cards measured 5 × 5 cm each. The graph gives three routes in the full web, one without the mouse and zero without the grass. Removing one string leaves one route when it is grass to grasshopper or mouse to owl, and two routes for each of the other three. These counts describe the model. Time to complete, physical assembly and child interpretation are pending.

## 📚 Sources

- [Lawrence Hall of Science SEPUP, Ecological Interactions](https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf#page=14) explains the direction of food-web arrows and shows these example relationships. The card turns part of that diagram into movable parts. The five links represent specific examples of feeding, including grass seeds eaten by mice. Real animals may have additional foods and predators. Removing a card tests paths in this model, and a count does not predict population change.

## 🔬 Checked science

- In a food web an arrow points from the thing that is eaten to the thing that eats it.[^1]
- An owl eats mice, and mice eat seeds and insects.[^2] A burrowing owl eats rodents and large insects.[^4] The page does not name grasshoppers, so that link is an example of a large insect and the counts apply to the model and not to a real field.
- A web gives a fuller picture than a single chain, which is why the owl has several paths from the grass.[^3] The source gives no rule that another path always remains, so the card's remaining path describes the model only. That grass feeds both the mouse and the grasshopper is likewise the example built into the web.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Flower pollen transfer*. Set the suggested age to 7–12 instead of 6–12. Set the time to 40 minutes instead of 25. Redraw the illustrations in the shared style. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add family play and discovery tasks to *String food web* and revise the trial instructions.
- **v2.0** — Add a worm or fungus challenge showing how the decomposer circle closes, and checked-science sources.
- **v1.1** — Shorten the English title and copy to fit the printable layout.
- **v1.0** — Introduce *Food web made of string* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "Arrows point from the thing that is eaten to the thing that eats it." Fetched 2026-12-15.

[^2]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "owls eat lots of mice and that mice eat seeds and insects" Fetched 2026-12-15.

[^4]: Burrowing owl, Smithsonian's National Zoo and Conservation Biology Institute. <https://nationalzoo.si.edu/animals/burrowing-owl>. "diets includes small birds, reptiles, fish, rodents and large insects" Fetched 2026-12-24.

[^3]: Disruptions in Ecosystems student book (PDF page 14), Lawrence Hall of Science SEPUP. <https://sepup.lawrencehallofscience.org/wp-content/uploads/sites/8/2022/09/Disruptions_in_Ecosystems_Student_Book.pdf>. "as a web that provides a more complete picture" Fetched 2026-12-15.
