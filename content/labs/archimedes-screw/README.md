# 🌀 Archimedes’ screw

Ages 8–12 with an adult nearby, about 40 minutes. Clear tubing wound four times round a 1.5 l bottle lifts water from a bowl into a catch box when the bottle is turned. Does it lift the same amount whichever way the child turns it? The child predicts, turns the bottle 20 times "as if closing the cap", pours the catch into a cup and measures it, then repeats "as if opening the cap" and closes again.

The closest lab is the [moving nut](../moving-nut/README.md), where a thread moves a nut the same distance each turn. Here the helix carries water: each winding holds a pocket of water at its lowest point, and turning slides the tube under the pocket so it climbs or sinks one winding per turn. The [siphon](../siphon-flow/README.md) also moves water through a tube, but only downhill. Nothing else in the book lifts water with a machine.

## 🧪 Family trial

Work at a kitchen table with everything on a tray with a rim. Provide one empty 1.5 l PET bottle with straight sides and its cap, 1.3 m of clear 8 mm tubing (6 mm bore), sticky tape (four 18 cm strips and two 5 cm strips), a bowl about 20 cm wide and 6 cm deep, a plastic box about 16 × 12 cm and at most 6 cm tall, a clear cup 9 cm tall, a ruler, a marker and scissors for the adult.

1. Lay the bottle on its side and draw a straight line along it. Mark a dot 3 cm from the bottom, then four more dots 4 cm apart. All five dots must lie on the straight part of the wall.
2. The adult cuts 1.3 m of tubing. Lay the tube across the line at the lowest dot with 3 cm of the end beyond the dot, and tape it there with a short strip.
3. With the bottom of the bottle on the left, lead the tube down the front, under the bottle and back over the top, crossing the line at the next dot. Make four windings. This gives a right-handed winding like an ordinary screw thread.
4. Tape the windings with the four long strips along the bottle and tape the top end at the last dot with a short strip, leaving about 3 cm free.
5. Put the bowl with 3 cm of water and the empty box side by side on the tray. Stand the bottom of the bottle in the bowl and hold the neck so the top end of the tube hangs over the box. The end swings round as the bottle turns, so a box catches the drips that a cup would miss.
6. Predict, then turn the bottle 20 times as if closing the cap (clockwise seen from the cap). Pour the caught water into the cup, measure its depth with the ruler, tip it back into the bowl, and repeat 20 times as if opening the cap, then closing again. Keep the tilt, the water depth and the number of turns the same.

With the right-handed winding, closing turns the lower opening forward into the water like a spoon and the pockets climb; opening runs them back into the bowl. A left-handed winding swaps the two directions. The card asks the open question and lets the table show which way works for the child's own screw. The repeat of the first direction shows how much two runs differ.

**Why it lifts.** Water in each winding settles at its lowest point. When the bottle turns, the tube slides under that pocket and the pocket ends up one winding higher, or lower if turned the other way. Vitruvius describes the same water screw, made of wood and turned by treading, in *De architectura*, book X. Rorres analyses how pitch, radius and tilt set the water each turn carries in "The turn of the screw: optimal design of an Archimedes screw" (*Journal of Hydraulic Engineering* 126(1), 2000). The everyday case on the card is the large screw pumps used at sewage works.

**Safety.** Follow the family water rule in the [shared guidance](../../guide/langs/en.md): we strongly recommend an adult stays at the table. Keep the bowl, box and cup on the rimmed tray, never put the tube in a mouth, and stop and wipe up as soon as water runs off the tray. Empty the bowl afterwards. Only the adult uses the scissors.

**Estimated budget.** About CZK 60–100 for 1.5 m of clear aquarium tubing and tape; the bottle is reused. Borrow the bowl, box, cup, tray, ruler, marker and scissors. These are planning estimates with no price survey.

## 📐 Geometry

The [model](scripts/archimedes_screw.py) reads [centimetres](dimensions.yaml). Running `make model archimedes-screw` measured and checked the following at the 35° working tilt.

| Check                                                  | Measured                                                                                   |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Tube on the bottle                                     | 4 windings of 31.05 cm, two 2.91 cm tails                                                  |
| Windings and tails along the wall (from the base)      | 2.63–19.37 cm, inside the 2–21 cm straight wall                                            |
| Lower opening, bottom and top of its circle            | 1.55 cm under, 6.02 cm above the 3 cm water surface                                        |
| Wound bottle above the bowl rim                        | 1.94 cm                                                                                    |
| Upper opening over ±60° of its swing past the bottom   | at least 4.28 cm above the box rim, 1.32 cm inside its length and 1.76 cm inside its width |
| Lift from the water surface to the lowest outlet point | 7.38 cm                                                                                    |
| Tilt above which the windings hold no water            | 82.6°                                                                                      |
| Largest pocket per winding at 35°                      | 25.6 cm of tube, 7.23 ml                                                                   |
| Cup depth if every pocket arrived full after 20 turns  | 5.05 cm, below the 9 cm rim                                                                |

A pocket exists only while tan(tilt) × pitch / (2π × radius) < 1, which is why a nearly upright bottle stops lifting. The pocket volume is a static upper bound from the 6 mm bore; the water each turn actually scoops depends on the inlet and turning speed. The opening render shows the start with an empty tube and box. Whether water leaves the end within ±60° of the bottom is an assumption to confirm in a trial.

The checks establish static fit. The amount of water lifted, the spread between runs, whether 2× faster turning changes it, tube kinks, tape hold on a wet bottle and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- An Archimedes screw lifts water, an old way to water fields and drain land.[^1] The card’s reason now says screws like this watered fields long ago.
- Turning the screw fills "buckets" (pockets) of water that are emptied at the top, a fixed number each turn.[^2] The source shows a bladed screw; the card’s tube wound on a bottle is a simplified model of it, and the pockets form only below a tilt limit.
- A water screw turned by people treading is described in Vitruvius, De architectura, book X.[^3]

## 📝 Changelog

- **v3.0** — Add the printable *Winding spacing and tilt* sheet and expand the illustrated build to 8 steps.
- **v2.0** — Add family play and discovery tasks to *Archimedes’ screw* and revise the trial heading.
- **v1.0** — Introduce *Archimedes’ screw* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Archimedes’ Screw (Optimal Design), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University). <https://www.math.nyu.edu/~crorres/Archimedes/Screw/optimal/optimal.html>. "One of the oldest machines still in use is the Archimedes screw, a device for lifting water for irrigation and drainage purposes." Fetched 2026-12-15.

[^2]: Archimedes’ Screw (Animations), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University). <https://www.math.nyu.edu/~crorres/Archimedes/Screw/ScrewAnimation.html>. "Each turn of the screw empties two "buckets" of water of the two-bladed screw and eight buckets of the eight-bladed screw." Fetched 2026-12-15.

[^3]: Archimedes’ Screw (Sources), Chris Rorres, Archimedes Home Page (Drexel University, hosted at New York University), quoting Vitruvius in Morgan’s 1914 translation. <https://www.math.nyu.edu/~crorres/Archimedes/Screw/SourcesScrew.html>. "thus the screw is turned by the treading of men." Fetched 2026-12-15.
