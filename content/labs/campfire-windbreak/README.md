# 🔥 Sheltered campfire

Ages 7–12 with an adult beside the flame, about 30 minutes. What does a tealight flame do when a hair dryer blows cold air at it from 60, 40 and 20 cm, and what changes inside a ring of stones? The child sets out two dishes, marks the distances, builds the ring, guesses, works the dryer and draws the results. The adult plugs in the dryer, lights and snuffs. The [windbreak with gaps](../windbreak-gap/README.md) compares a solid fence with a slatted one and counts how often a paper strip lifts behind it. Here the shelter protects a real flame, and the lab carries the fire-safety routine. The trail leads on to the [wet sock warmth](../wet-sock-warmth/README.md).

## 🧪 Family trial

Choose concrete or stone paving on a terrace or in a yard on a dry day with no wind, away from grass, bushes, hedges and wooden walls. A tiled floor in a room without draughts also works; air the room afterwards. Do not run this test in a forest or on dry grass, and follow local fire rules and any current fire ban. Provide two tin dishes 10 cm across, two tealights, eight dry stones at least 7 cm tall and about 8 cm wide, with two spare ones for gaps, chalk, a pencil, a tape measure, a metal pan lid 12–14 cm across, matches kept by the adult and a hair dryer with a cold setting. The lid must fit inside the ring of stones, whose opening is nearly 16 cm.

1. Stand the dishes on level paving with the wicks 40 cm apart and a tealight in each. Hold the zero of the tape measure at one wick, pull the tape out sideways, not towards the other dish, and draw chalk lines at 20, 40 and 60 cm. Do the same at the other dish, in the same direction. Put the tape away.
2. Before any flame is lit, the child stands eight stones close together round one dish, 3 cm from it, fills any gap left with another stone, and presses each to see that it holds. Standing beside the lines, the child checks that the wick shows over the stones without leaning over the ring. If it is hidden, choose a lower stone, but at least 7 cm tall.
3. In each box of the table the child draws a guess in the left half: an upright flame, a leaning flame or smoke. The result goes in the right half.
4. The child lays the switched-off dryer on its side at the 60 cm line of the bare dish, nozzle towards the wick. The adult plugs it in, using an outdoor-rated extension lead outdoors, and runs the lead over dry ground away from any water.
5. The adult ties back long hair, lights the tealight and puts the matches away from the dryer. If the flame leans before the dryer is on, there is a draught: find a calmer spot or stop.
6. From behind the dryer the child switches on the lowest cold setting, counts to ten, switches it off and draws what the flame did. The adult snuffs the flame. Only then does the child move the dryer to 40 cm and later to 20 cm. The adult lights the tealight again before each run.
7. Repeat the three runs at the dish in the ring.

Two dishes replace a rebuild beside a hot one, so nobody handles stones near a flame that has just gone out. Keep the same kind of dish and tealight, the dryer setting, the count and the order of distances. Only the stones change. Repeat each row once more before drawing conclusions, because the flame can behave differently from one run to the next. For the hardest challenge wait until the dish is cool, leave three stones facing the dryer, guess and repeat the 20 cm run.

**Flame-free option.** Instead of the tealight, push a pencil into a lump of modelling clay in the dish and tape a 1 × 3 cm napkin strip to its top. The strip swings in moving air and hangs still in sheltered air, so the child can run the same test without a flame.

**Why the flame goes out.** A candle burns wax vapour rising from the wick, as Michael Faraday showed in *The Chemical History of a Candle*. A fast air stream pushes the flame away from the wick and cools it, so the flame can no longer keep the vapour burning and goes out. Stones taller than the flame stand in the way of the low air stream, so most of it goes over and round them. The card gives this cause and leaves the result to the test. A large campfire behaves differently: wind feeds it with air and carries sparks away, so a ring of stones does not make a fire safe in wind. The family guide therefore says to skip fire in wind.

**Safety.** Fire needs direct adult assistance throughout. Only the adult holds the matches, lights, guards and puts out the flame, and the child works the cold dryer from behind it, holds it by the handle and is never downwind of the flame. Put the tealight out by covering it with the lid, never with water, which can spatter hot wax. Let the dish and stones cool before touching them. Use the hair dryer only on its cold setting, keep its lead and plug dry and away from water, and switch it off and lay it in place before the adult lights the tealight. The child moves it only when the flame is out. Stop at once if wind rises, wax spills out of the tealight cup or anything near the dish catches. Use dry stones: stones from a river or pond can crack when heated in a real campfire. These directions follow the family safety guidance in [the reading guide](../../guide/langs/en.md). That stones from water can crack in a fire: unable to verify, kept as a precaution.

**Estimated budget.** Allow about CZK 30 for a pack of tealights and chalk. Reuse two tin dishes, collect the stones and borrow the tape measure, lid and hair dryer. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/campfire_windbreak.py) reads [centimetres](dimensions.yaml). Running `make model campfire-windbreak` measured a 3.8 cm tealight in each 10 cm dish, 40 cm apart, with the modelled flame from 1.88 to 4.38 cm above the paving. Eight stones 8 cm long, 6 cm deep and 7 cm tall stand on an 11 cm radius. Each joint between stones is 0.42 cm, and the inner faces stand 2.85 cm from the dish rim. The lowest stone, at 6.51 cm, rises 2.13 cm above the flame tip. Removing one stone leaves a 7.56 cm opening. A 13 cm lid fits the 15.7 cm opening of the ring. The dryer lies on its side with its axis 3.5 cm above the paving, inside the flame's height range.

| Nozzle from wick (cm) | Axis height (cm) | Clearance if aimed at the ring (cm) |
| --------------------- | ---------------- | ----------------------------------- |
| 60                    | 3.5              | 46.0                                |
| 40                    | 3.5              | 26.0                                |
| 20                    | 3.5              | 6.0                                 |

The flame height of 2.5 cm and its width are estimates for the illustration and the cover check, not measurements. The clearance uses the nominal 6 cm stone depth; the deepest modelled stone reaches 0.15 cm further out. The checks establish static fit only. Whether the flame stands, flickers or goes out at each distance, with and without stones, depends on the dryer's air speed, the stones and the tealight and needs a physical trial. No air-flow simulation or family results are recorded.

## 🔬 Checked science

- A candle burns the vapour of its fuel, so the flame needs that vapour to stay at the wick.[^1] This is the explanation the card relies on; the source describes a still candle, not a flame in a strong draught.
- Cooling the vapour makes it condense, so a stream of air that cools the vapour can stop the burning.[^2] The source shows the cooling and condensing, not a measurement for a hair dryer.
- Currents of air change the shape of a flame.[^3]
- A campfire is not built in windy conditions, and a pit is ringed with a barrier.[^4][^5] The card's tealight is far smaller than a campfire; the source covers real fires only.
- Air that meets a windbreak goes over it and round its ends.[^6] The source describes rows of trees, not a small ring of stones.

## 📝 Changelog

- **v3.1** — Clarify the supplies, steps 2 and 3 and building step 3. Correct the English wording of the link to the next lab, the challenges and step 4. Redraw the walkthrough. Ask for 10 stones instead of 8, two of them spare.
- **v3.0** — Add a simpler start and a link to *Wet sock warmth*. Redraw the illustrations in the shared style. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Sheltered campfire* and revise the trial instructions.
- **v1.1** — Give the adult the cooled stone setup and check the child's view of the unlit wick before repeating.
- **v1.0** — Introduce *Sheltered campfire* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: The Chemical History of a Candle, Michael Faraday (1860), Internet History Sourcebooks, Fordham University. <http://www.fordham.edu/halsall/mod/1860Faraday-candle.asp>. "that is the vaporous condition of the fuel" Fetched 2026-12-15.

[^2]: The Chemical History of a Candle, Michael Faraday (1860), Internet History Sourcebooks, Fordham University. <http://www.fordham.edu/halsall/mod/1860Faraday-candle.asp>. "if I allow the vapor time to cool, it becomes condensed into a liquid or solid" Fetched 2026-12-15.

[^3]: The Chemical History of a Candle, Michael Faraday (1860), Internet History Sourcebooks, Fordham University. <http://www.fordham.edu/halsall/mod/1860Faraday-candle.asp>. "Many of the flames you see here vary very much in their shape by the currents of air blowing around them in different directions" Fetched 2026-12-15.

[^4]: How to Put Out a Campfire, Smokey Bear campaign (USDA Forest Service, National Association of State Foresters, Ad Council). <https://smokeybear.com/en/prevention-how-tos/campfire-safety>. "Find an area with no gusty winds and avoid open fields." Fetched 2026-12-15.

[^5]: How to Put Out a Campfire, Smokey Bear campaign (USDA Forest Service, National Association of State Foresters, Ad Council). <https://smokeybear.com/en/prevention-how-tos/campfire-safety>. "Place a metal fire ring around your fire to add a barrier." Fetched 2026-12-15.

[^6]: How Windbreaks Work, Nebraska Forest Service. <https://nfs.unl.edu/how-windbreaks-work/>. "large quantities of air move up and over the top or around the ends of the windbreak" Fetched 2026-12-24.
