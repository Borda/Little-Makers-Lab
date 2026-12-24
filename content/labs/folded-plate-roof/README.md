# 🏗️ Folded-plate roof

How far does a small box sink on a folded roof with open ends, and how far with two end panels? The child reads the height of the box, adds coins and reads it again. [Bridge from one sheet](../paper-bridge/) compares folds, while this model keeps the same folds and adds end panels. Show a friend both settings. Take the box off and peel the tape from the panels to reset.

## 🧪 Family trial

Work on a level indoor table. The child cuts a 20 × 18 cm roof and two 16 × 5 cm end panels from thin card, such as a cereal box. The panels come from the template. Without a printer, draw the wave with peaks 4 cm from both ends and a notch in the middle that ends 2 cm above the bottom edge.

Fold the roof in half, then fold each free edge back to the first fold. This makes four equal strips without any lines to rule. Set two 5 cm stacks of books 15 cm apart, with a side of at most 16 cm along the roof so that it overhangs at both ends. Each long edge of the roof rests on 5 mm of book. Tape both long edges to the books. Choose books that tape does not harm.

Put a full tea box on both ridges, stand a ruler on the book beside it and read the height of its top edge at eye level. Add equal coins one at a time. Stop at ten coins or a drop of 10 mm. The difference between the two heights is the drop, so a ruler whose scale starts above its end still gives the right answer. Repeat with both panels taped on and the same number of coins. The age challenges remove one panel or cut windows in both. Take the load off if the card starts to tear.

The first try can fail in two ways that the guide shows. The books can slide apart, or the box can tilt when it sits off centre.

## 🔬 Checked science

- End panels hold the shape of the folds at their edges and help stiffen a prismatic folded structure.[^1]

## 📐 Design and trial limits

Use reused card and books. Estimated material cost CZK 50, zero purchases recorded. The [model](scripts/folded_plate_roof.py) uses the [dimensions](dimensions.yaml) to check fold lengths, load contact and clearance below the end panels. It gives a 16 cm roof width over a 15 cm gap, a 3 cm ridge rise and 3 cm between the panels and the table. The panels hang from the roof, clear of the table and 0.97 cm in front of the books.

With rigid strips and both ridges 1 cm lower, the outer strips lie flatter and the middle fold ends 3.35 cm above the table. The drawings use this shape. The model does not predict how far real card sinks. A physical trial must still show that ten coins give a readable drop in both settings before the card takes a permanent crease.

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Tiled roof*. Set the suggested age to 7–12 instead of 10–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Roof folds and ends* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Folded-plate roof* and revise the trial instructions.
- **v1.0** — Introduce *Folded-plate roof* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: *Selected Methods of Analysis of Folded Plate Structures*, Utah State University, abstract. <https://digitalcommons.usu.edu/gradreports/1772/>. "formed by monolithically joining rectangular plates along their edges and stiffening them by transverse diaphragms". Fetched 2026-12-20.
