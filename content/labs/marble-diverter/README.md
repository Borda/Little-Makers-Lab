# 🤖 Marble track switch

Can a single movable flap send the same marble to either cup? This 30-minute card for ages 7–12 tests how a physical switch selects one of two routes and whether the same setting gives the same result again. Age and duration are estimates.

## 🧪 Family trial

1. On a clear, stable indoor table, build a 24 cm square ramp with folded rails 12 cm apart and a 9 cm divider centred at the exit. Tape the rail flanges outside the track. Use tape across one side of the butt joint as a flexible hinge for the flap. Swing it against each rail before releasing the marble.
2. Support the ramp on a sturdy box, with the upper end propped on a 4 cm thick book. Put matching rectangular cups together below the two exits, with the ramp just above their rims. Label them A and B as in the [plan views](drawings/positions.svg). Mark the start halfway between the rails, 3 cm below the upper edge.
3. Set the flap to position 1, then 2, then 1 again. Predict the destination before each release. Use the same 1.5 cm marble, release point, ramp angle and cups each time. Let go without pushing. Record A, B or miss beside each prediction. Stop and retrieve the marble if it leaves the setup.

The expected sequence is B, A, B. The return run checks repeatability. If the flap moves during a run, check that its free end touches the rail before repeating. The card tests a manually selected route. Railway points also select a route at a junction. [Network Rail’s description of railway points](https://www.networkrail.co.uk/rail-travel/delays-explained/signals-and-points-failure/)

## 📐 Geometry

The [Blender assembly](scripts/marble_diverter.py) uses the [dimensions in centimetres](dimensions.yaml). In both states the free end came within 0.015 cm of its rail and provided at least 5.95 cm between the widest extent of the flap and the open-side rail. The 1.5 cm marble had 4.44 cm of lateral centre positions available at each exit. The two tub mouths covered the corresponding exit ranges with the rims 1 cm below the deck. Both supports touched the underside, and both rail and divider heights measured 2.5 cm in the model inputs. The saved scene shows position 1.

Rolling, bounce, tape stiffness and landing in the cups need a physical trial. Try a printed copy with a child to check the hinge instructions and table legibility.

## 🧰 Supplies and safety

Estimated materials cost is CZK 0 with salvaged card, two clean dessert tubs, borrowed household items and a marble the family already has. Expected consumable cost is under CZK 15 for tape if it comes from a new roll. The adult cuts the pieces. Keep the marble away from young children because small round objects can cause choking. [American Academy of Pediatrics choking guidance](https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx)

## 🔬 Checked science

- Railway points move trains from one track to another at a junction, so a switch chooses between routes.[^1] The source describes what points do, not a flap, so the card’s flap that closes one lane is a simplified model of a route switch.
- Marbles are a leading choking hazard, so the marble stays away from young children.[^2]

## 📝 Changelog

- **v3.0** — Add the printable *Diverter parts* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Marble track switch* and revise the trial instructions.
- **v1.1** — Shorten the build steps and add checked-science sources behind each claim.
- **v1.0** — Introduce *Marble track switch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Signals and points failure, Network Rail. <https://www.networkrail.co.uk/rail-travel/delays-explained/signals-and-points-failure/>. "Points, also called switches or turnouts, are devices that let trains move from one track to another at junctions." Fetched 2026-12-15.

[^2]: Choking Prevention for Babies & Children, HealthyChildren.org (American Academy of Pediatrics). <https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/Choking-Prevention.aspx>. "Balloons, balls, marbles, pieces of toys and foods (small round objects) cause the most choking deaths." Fetched 2026-12-15.
