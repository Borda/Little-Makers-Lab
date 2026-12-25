# 🤖 Marble track switch

Can a single movable flap send the same marble to either station? This 35–60-minute card for ages 7–12 tests how a physical switch selects one of two routes and whether the same setting gives the same result again. The track is built into a box lid, so its rim catches the marble and the whole toy can be put away and used again. Age and duration are estimates.

## 🧪 Family trial

1. The child glues the pattern onto thin card, cuts two rails, the divider and the flap, and folds them along the dashes. The adult pierces the two rings on the flap and later one dot in the lid, three holes in all.
2. Tape the rails 12 cm apart into a lid that measures at least 22 × 17 cm inside, with their feet facing out. Fold the flap in half, glue only the inside of its wall and lay its two pierced ends over each other. Pin it to the lid 7 cm from the lower rim, turn the lid over, open the legs flat and tape over them. Tape the 6.5 cm divider to the lower rim with its notch above the pierced ends of the flap.
3. Mark the start halfway between the rails, 3 cm below their upper ends. Write A and B in the two stations. Slide 3 cm of a 4 cm thick book under the upper end.
4. Write three guesses, then run the flap in position 1 with its tip on the rail by A, position 2 with its tip on the rail by B, and position 1 again, as in the [plan views](drawings/positions.svg). Use the same marble, start and slope. Let go without pushing. Take the marble out before moving the flap.

The expected sequence is B, A, B. The return run checks repeatability. The settings are named by the station beside the rail, because left and right swap when the child stands behind the start.

In the harder challenge the flap points straight at the start. The marble can then pass on either side, so the count over ten runs is open.

## 📐 Geometry

The [Blender assembly](scripts/marble_diverter.py) uses the [dimensions in centimetres](dimensions.yaml). In both states the tip came within 0.017 cm of its rail. The pin lies on the middle line and the flap has a foot on each side, so both settings are mirror images. The two pierced ends reach 1.41 cm from the pin and the foot of the divider starts at 1.70 cm. The gap between the flap and the divider is 1.10 cm, less than the 1.5 cm marble. Each station is 5.97 cm wide. In a 26 cm long lid the slope is 9.9° and the open legs of the pin stay 1.14 cm above the table. The flap pointing at the start clears the waiting marble. Every cut part fits one A4 sheet without a join. In the saved scene the marble waits on the table.

Rolling, bounce from the lower rim, the friction of the pin and the strength of the folds need a physical trial.

## 🧰 Supplies and safety

Estimated materials cost is CZK 0 with a salvaged lid and card, borrowed household items and a marble the family already has. Expected consumable cost is under CZK 20 for one split pin, tape and glue. Keep the marble and the split pin away from young children because small round objects can cause choking.[^2]

## 🔬 Checked science

- Railway points move trains from one track to another at a junction, so a switch chooses between routes.[^1] The source does not describe a flap. The card’s flap blocks one lane, which is a simplified model of a route switch.
- Marbles are among the most common causes of choking deaths, so the marble stays away from young children.[^2]

## 📝 Changelog

- **v5.0** — Build the track into a box lid and turn the flap on a split pin instead of a tape hinge. Two stations inside the rim replace the cups and the tall box. Give the time as 35–65 minutes. Redraw the pictures and the *Switch parts* sheet.
- **v4.0** — Add a simpler start and a link to *Sorting by diameter*. Set the time to 40 minutes instead of 30. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Diverter parts* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Marble track switch* and revise the trial instructions.
- **v1.1** — Shorten the build steps and add checked-science sources behind each claim.
- **v1.0** — Introduce *Marble track switch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^2]: Choking Prevention, American Academy of Pediatrics, HealthyChildren.org, Common choking hazards. <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Balloons, balls, marbles, pieces of toys and foods (small round objects) cause the most choking deaths." Fetched 2026-12-24.

[^1]: Signals and points failure, Network Rail. <https://www.networkrail.co.uk/rail-travel/delays-explained/signals-and-points-failure/>. "Points, also called switches or turnouts, are devices that let trains move from one track to another at junctions." Fetched 2026-12-24.
