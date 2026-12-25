# 🌀 Archimedes’ screw

Ages 7–12 with an adult nearby, about 45–80 minutes. Clear tubing wound four times round a 1.5 l bottle carries water from a bowl to a trough when a crank turns the bottle. Does it lift the same amount whichever way the child turns it? The child predicts, cranks 20 times “as if closing the cap”, pours the catch into a cup and measures it, then repeats “as if opening the cap” and closes again. The adult trims the tube and starts the cuts in two milk cartons; the child does the rest. The trail goes on to the [water wheel](../water-wheel/README.md), where falling water does the turning.

The closest lab is the [moving nut](../moving-nut/README.md), where a thread moves a nut the same distance each turn. Here the helix carries water: each winding holds a pocket of water at its lowest point, and turning slides the tube under the pocket so it climbs or sinks one winding per turn. The [siphon](../siphon-flow/README.md) also moves water through a tube, but only downhill. Nothing else in the book lifts water with a machine.

## 🧪 Family trial

Work at a kitchen table with everything on a rimmed tray at least 38 × 24 cm. Provide one empty, dry 1.5 l PET bottle with straight sides and its cap, 1.5 m of clear 8 mm tubing (6 mm bore), plastic parcel tape (two 5 cm, four 14 cm and two 34 cm strips and a scrap for the notch), two 1 l milk or juice cartons 9.5 × 6.5 cm and at least 19 cm tall, a wooden clothes peg, two flat craft sticks 11 × 1 cm, three rubber bands, the printed sheet, a bowl about 20 cm wide and 6 cm deep, a clear cup 9 cm tall, a ruler, a marker and scissors.

1. Lay the bottle on its side and draw a straight line along it. Line up the thick line of the printed strip with the base and copy five dots: the first 3 cm from the base, then every 4 cm. All five must lie on the straight part of the wall. A ruler replaces the strip.
2. With the base on the left, lay the tube across the lowest dot, leave 3 cm sticking up and tape it at the dot. Lead it down the front, under the bottle to the far side and over the top to the next dot. Make four windings. This gives a right-handed winding like an ordinary screw thread.
3. Tape the tube at the last dot. The adult cuts it 3 cm past the dot, so the length fits whichever bottle is used. Stick four 14 cm strips along the bottle, then wrap a 34 cm strip round each end of them. Each ring sticks to itself, so it does not depend on tape holding on a wet bottle. The rings leave both tube mouths free.
4. Tighten the cap and wrap a rubber band round it for grip. Clip the peg over the ends of two stacked sticks, open the other ends over the cap and wrap one rubber band on each side of it. The peg is the handle. The cap must be tight, or the opening direction may loosen it.
5. Stand the first carton up, trace the notch on a wider side and draw a sloping line on both narrow sides, from the top corner at the notch to 10 cm above the table. The adult snips in at the top and the child cuts. Tape covers the thin edge of the notch. This is the tower. Without a printer the notch is 3 cm wide with its bottom 17.5 cm above the table.
6. Close the second carton, lay it on a narrow long side and cut it down to 6 cm. This is the trough.
7. Stand the bowl, the trough and the tower close together in a row. Pour 8 cm of water into the tower as ballast. Rest the bottle base on the bowl floor and its neck in the notch. Turn the crank once dry, then pour 3 cm of water into the bowl.
8. Predict, then hold the tower and crank 20 times as if closing the cap (clockwise seen from the cap). Slide the trough out sideways, pour the catch into the cup, measure its depth in millimetres and return it. Stand the bottle upright in the bowl until the tube drains. Repeat as if opening the cap, then closing again. The tower keeps the tilt the same; keep the water depth and the number of turns the same too.

If nothing flows either way, the lower opening does not dip into the water or the tube is kinked. If the crank turns and the bottle does not, the bands are loose. Both faults are pictured on the last building page. The simpler start is the bare wound bottle, turned by hand over the bowl after step 3.

With the right-handed winding, closing turns the lower opening forward into the water like a spoon and the pockets climb; opening runs them back into the bowl. A left-handed winding swaps the two directions. The card asks the open question and lets the table show which way works for the child's own screw. The repeat of the first direction shows how much two runs differ.

**Why it lifts.** Water in each winding settles at its lowest point. When the bottle turns, the tube slides under that pocket and the pocket ends up one winding higher, or lower if turned the other way. Vitruvius describes the same water screw, made of wood and turned by treading, in *De architectura*, book X. Rorres analyses how pitch, radius and tilt set the water each turn carries in "The turn of the screw: optimal design of an Archimedes screw" (*Journal of Hydraulic Engineering* 126(1), 2000). The card names the old use on fields and asks the child to find another screw thread at home.

**Safety.** Follow the family water rule in the [shared guidance](../../guide/langs/en.md): we strongly recommend an adult stays at the table. Keep the bowl, trough, tower and cup on the rimmed tray, never put the tube in a mouth, and stop and wipe up as soon as water runs off the tray. Empty the bowl and the tower afterwards. The adult cuts the tubing and makes the first cut in each carton; the child cuts the thin carton along the lines.

**Estimated budget.** About CZK 60–100 for 1.5 m of clear aquarium tubing and tape; the bottle, the cartons and the peg are reused, and two craft sticks and three rubber bands cost a few crowns. Borrow the bowl, cup, tray, ruler, marker and scissors. These are planning estimates with no price survey.

## 📐 Geometry

The [model](scripts/archimedes_screw.py) reads [centimetres](dimensions.yaml). Running `make model archimedes-screw` finds the tilt that the notch sets and checks the following.

| Check                                                  | Measured                                                                                          |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| Tube on the bottle                                     | 4 windings of 31.05 cm, two 2.91 cm tails                                                         |
| Windings and tails along the wall (from the base)      | 2.63–19.37 cm, inside the 2–21 cm straight wall                                                   |
| Tilt set by the 17.5 cm notch                          | 34.5°, with the notch at the neck 26.51 cm from the base                                          |
| Lower opening, centre                                  | 1.56 cm under the 3 cm water surface at the bottom of its turn, 6.05 cm above it at the top       |
| Wound bottle above the bowl rim                        | 1.77 cm                                                                                           |
| Upper opening over ±60° of its swing past the bottom   | at least 4.14 cm above the trough rim, 1.44 cm inside its width and 5.51 cm inside its length     |
| Crank with a 7.5 cm radius                             | passes at least 1.56 cm from the tower over the full turn                                         |
| Tower with 8 cm of water                               | 461 g of ballast; a sideways push of about 1.2 N at the notch would tip it, so the child holds it |
| Lift from the water surface to the lowest outlet point | 7.24 cm                                                                                           |
| Tilt above which the windings hold no water            | 82.6°                                                                                             |
| Largest pocket per winding                             | 25.6 cm of tube, 7.25 ml                                                                          |
| Cup depth if every pocket arrived full after 20 turns  | 5.06 cm, below the 9 cm rim                                                                       |

A pocket exists only while tan(tilt) × pitch / (2π × radius) < 1, which is why a nearly upright bottle stops lifting. The pocket volume is a static upper bound from the 6 mm bore; the water each turn actually scoops depends on the inlet and turning speed. The opening render shows the start with an empty tube and trough. Whether water leaves the end within ±60° of the bottom is an assumption to confirm in a trial.

The checks establish static fit. The amount of water lifted, the spread between runs, tube kinks, the grip of the crank in both directions, how far the base wanders in the bowl, the wear of the taped notch and completion by a child, above all winding the springy tube and stretching the bands over the sticks at age 7, need a physical trial. So does the effect of 4 cm of water in the challenge for ages 10–12. No family results are recorded.

## 🔬 Checked science

- An Archimedes screw lifts water, an old way to water fields and drain land.[^1] The card’s reason now says screws like this watered fields long ago.
- Turning the screw fills "buckets" (pockets) of water that are emptied at the top, a fixed number each turn.[^2] The source shows a bladed screw; the card’s tube wound on a bottle is a simplified model of it, and the pockets form only below a tilt limit.
- A water screw turned by people treading is described in Vitruvius, De architectura, book X.[^3]

## 📝 Changelog

- **v5.0** — Turn *Archimedes' screw* into a cranked pump. Rest the bottle neck in the notch of a water-filled milk carton tower, which sets the tilt instead of a card triangle. Add a crank from two craft sticks, a clothes peg and rubber bands. Catch the water in a trough cut from a second carton. Lock the tape strips under two closed rings. Redraw the pictures and the template in 8 steps. Set the time to 45–80 minutes.
- **v4.0** — Add a simpler start and a link to *Water wheel*. Set the suggested age to 7–12 instead of 8–12. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Add the printable *Winding spacing and tilt* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Archimedes’ screw* and revise the trial heading.
- **v1.0** — Introduce *Archimedes’ screw* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Archimedes’ Screw (Optimal Design), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University). <https://www.math.nyu.edu/~crorres/Archimedes/Screw/optimal/optimal.html>. "One of the oldest machines still in use is the Archimedes screw, a device for lifting water for irrigation and drainage purposes." Fetched 2026-12-15.

[^2]: Archimedes’ Screw (Animations), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University). <https://www.math.nyu.edu/~crorres/Archimedes/Screw/ScrewAnimation.html>. "Each turn of the screw empties two "buckets" of water of the two-bladed screw and eight buckets of the eight-bladed screw." Fetched 2026-12-15.

[^3]: Archimedes’ Screw (Sources), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University), quoting Vitruvius in Morgan’s 1914 translation. <https://www.math.nyu.edu/~crorres/Archimedes/Screw/SourcesScrew.html>. "thus the screw is turned by the treading of men." Fetched 2026-12-15.
