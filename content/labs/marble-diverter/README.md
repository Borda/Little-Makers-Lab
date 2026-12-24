# 🤖 Marble track switch

Can a single movable flap send the same marble to either cup? This 40-minute card for ages 7–12 tests how a physical switch selects one of two routes and whether the same setting gives the same result again. Age and duration are estimates.

## 🧪 Family trial

1. The adult cuts the 20 cm square board of thick cardboard in advance. The child glues the pattern onto thin card, cuts two rails, the divider and the flap, and folds the rails and the divider to a right angle.
2. Tape the rails 12 cm apart with their feet facing out and the 7 cm divider in the middle of the lower edge. Tape across the upright joint makes a hinge for the 8 cm flap. Its bottom edge stays free. Turn the flap to each rail before the first run.
3. Mark the start halfway between the rails, 3 cm below the upper edge. Rest the track on a sturdy box and a 4 cm thick book, with its lower edge 2 cm in front of the box, and tape both sides to the box. Put matching cups A and B together below the two exits, about 1 cm under the board.
4. Write three guesses, then run the flap in position 1 with its tip on the rail by A, position 2 with its tip on the rail by B, and position 1 again, as in the [plan views](drawings/positions.svg). Use the same marble, start and slope. Let go without pushing. Take the marble out before moving the flap.

The expected sequence is B, A, B. The return run checks repeatability. The settings are named by the cup beside the rail, because left and right swap when the child stands behind the start.

In the harder challenge the flap points straight at the start. The marble can then pass on either side, so the count over ten runs is open.

## 📐 Geometry

The [Blender assembly](scripts/marble_diverter.py) uses the [dimensions in centimetres](dimensions.yaml). In both states the free end came within 0.020 cm of its rail and left 5.96 cm on the open side. The 1.5 cm marble had 4.44 cm of lateral centre positions available at each exit. The two cup mouths covered the exits with the rims 1 cm below the deck, and the cups stood clear of the box. The flap pointing at the start clears the waiting marble. Every cut part fits one A4 sheet without a join. In the saved scene the marble waits on the table.

Rolling, bounce, tape stiffness and landing in the cups need a physical trial.

## 🧰 Supplies and safety

Estimated materials cost is CZK 0 with salvaged card, two clean dessert tubs, borrowed household items and a marble the family already has. Expected consumable cost is under CZK 15 for tape and glue. A stack of books can replace the box, and it can be made the right height for the cups. Keep the marble away from young children because small round objects can cause choking.[^2]

## 🔬 Checked science

- Railway points move trains from one track to another at a junction, so a switch chooses between routes.[^1] The source does not describe a flap. The card’s flap blocks one lane, which is a simplified model of a route switch.
- Marbles are among the most common causes of choking deaths, so the marble stays away from young children.[^2]

## 📝 Changelog

- **v4.0** — Add a simpler start and a link to *Sorting by diameter*. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Diverter parts* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Marble track switch* and revise the trial instructions.
- **v1.1** — Shorten the build steps and add checked-science sources behind each claim.
- **v1.0** — Introduce *Marble track switch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Choking Prevention, American Academy of Pediatrics, HealthyChildren.org, Common choking hazards. <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Balloons, balls, marbles, pieces of toys and foods (small round objects) cause the most choking deaths." Fetched 2026-12-24.

[^1]: Signals and points failure, Network Rail. <https://www.networkrail.co.uk/rail-travel/delays-explained/signals-and-points-failure/>. "Points, also called switches or turnouts, are devices that let trains move from one track to another at junctions." Fetched 2026-12-24.
