# 🌬️ Weather vane

Can the child tell which side a breeze comes from by looking at an arrow on a pivot? Ages 7–12, about 35–65 minutes. An adult only makes the hole in the bottle lid. The [paper windsock](../paper-windsock/README.md) shows the first sideways movement of a hanging tube. Here the child compares the direction of a pivoted arrow after a breeze turns its broad tail. The [cup anemometer](../cup-anemometer/README.md) turns on the same kind of bottle stand, so one stand can serve both labs. This guide builds the stand from the start.

## 🧪 Family trial

Use two sheets of thin A4 card, such as the front and back of a cereal box, a coin 2 cm wide, a felt-tip pen cap about 4.5 cm long, a 30 cm skewer and a 0.5 l plastic bottle about 22 cm tall with its lid, filled with small stones. Dry play sand works too. A Czech 1 CZK coin or a British penny has the right width. Choose a pen cap with a closed end, wide enough to turn loosely on the skewer. Many caps have a small air hole at the end: use one only if the skewer cannot pass through it. Keep the coin, cap and stones away from children who still put things in their mouths.

**Arrow.** Trace the printed arrow twice onto card and cut out both. Tape the coin into the point of one arrow on the plain side, with its centre 3 cm from the tip. Glue the point around the coin and the tail, and leave the shaft between them dry. Press the second arrow on top. Rest the closed arrow across a pencil on the table, find where it balances and draw a line there. Push the pen cap between the two dry layers from below, closed end first, until its open end is level with the lower edge of the shaft. The cap can still slide, so the child can level the arrow on the skewer before taping the cap on both sides.

**Why the coin matters.** An arrow cut from card alone balances exactly at the middle of its own surface. Wind then pushes equally on both sides of the cap and gives the arrow no reason to face it. The coin moves the balance point about 4 cm towards the point, so most of the card lies behind the cap. Never leave it out.

**Stand.** An adult makes a hole in the middle of the lid with an awl. The skewer stands on the bottom of the bottle, point down and blunt end up, held by the stones below and the lid above. Leave the arrow on the skewer while playing and take the skewer out afterwards. Stop if the bottle rocks or the coin or cap loosens.

**Test.** Use a level indoor table away from draughts. Tape mark 1 on the left and mark 2 on the right, each 25 cm from the side of the bottle. Turn the red point away from you before each trial and draw all three guesses first. Watch still air for 10 seconds. Then hold the 15 × 15 cm card upright, level with the arrow, and wave it three times from the mark towards the bottle. Match the length and pace of the strokes at both marks and wait until the arrow stops. Each stroke ends halfway, 12.5 cm from the bottle, because the tail sweeps up to 12 cm from the skewer. Repeat if a stroke was too weak. Hand strokes vary, so a short set can give only a partial turn.

**Estimated budget.** CZK 0–50 with a reused bottle, a cereal box, an old pen cap and collected stones. The coin can be taken out again. Borrow the awl, scissors, ruler, pencil and marker. No purchases or current prices recorded.

## 📐 Geometry

The [model](scripts/wind_vane.py) uses [centimetres](dimensions.yaml) and passed with these values.

- **Arrow.** Both layers are 20 cm long with a point 4 × 4 cm, a shaft 2 cm high and a tail 6 cm high. The coin keeps 0.34 cm of card beside it. The arrow with its cap weighs about 10 g and balances 8.05 cm from the tip. With cards of 300 to 500 g/m² the balance point moves between about 7.4 and 8.5 cm, so the child finds it by trial.
- **Bearing and balance.** The skewer has 0.60 cm of play in the cap. The centre of mass hangs 2.95 cm below the point where the cap rests on the skewer, so the arrow rights itself. The cap stops any lean at 4.1 degrees, which a cap about 0.26 cm off balance already reaches. The leaning tail then still passes 0.96 cm above the height of the lid.
- **Wind side.** The middle of the card lies 4.07 cm behind the cap. A cautious estimate for an arrow almost in line with the wind still puts the push 2.63 cm behind it.
- **Stand and wind.** Typical drag values put the start near 0.4 m/s and the tipping wind near 9.5 m/s. The waving card stops 3.75 cm from the turning tail. These are estimates for planning, not measurements.

The masses, friction and drag are assumed. The build with a straw and a pin in a pencil eraser was replaced by this one, so nothing from an earlier build counts as a trial of it. The fit and grip of real pen caps, the hold of the glue and tape, turning in the breeze from a waved card, print readability and usability still need a family trial.

## 🔬 Checked science

- A wind vane always points to where the wind comes from.[^1]
- Wind pushes hardest on the largest surface, so the tail is pushed away from the wind and the small end points into it.[^2]
- A real vane carries a flat plate edge-on to the wind and a counterweight that doubles as the pointer, so the card tail and the point with a coin inside are a simplified copy.[^3]
- A wind is named for the direction it blows from.[^4]

## 📝 Changelog

- **v5.0** — Rebuild *Weather vane* on a bottle of stones: a double card arrow with a coin in its point carries a pen cap that turns on a skewer, so no pin is needed. Add a printable arrow, two build steps and new drawings. Measure the 25 cm from the bottle. Set the time to 35–65 minutes.
- **v4.0** — Add a simpler start and a link to *Comet’s ion tail*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Weather vane* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v2.0** — Replace the Improve idea with a taped paper-strip tail and add checked-science sources.
- **v1.0** — Introduce *Weather vane* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Aviation Science Activities for Elementary Grades, Federal Aviation Administration. <https://www.faa.gov/sites/faa.gov/files/education/educators/curriculum/k12/Elem_Aviation_Science_Activities.pdf>. "Vane will move with the wind, always pointing in the direction from which the wind is blowing." Fetched 2026-12-15.

[^2]: Water Rocketry, Stability – Weathervane, NASA Glenn Research Center. <https://www.grc.nasa.gov/WWW/k-12/rocket/BottleRocket/journey102stabil6.htm>. "the greatest force is on the largest surface area" and "the small end points into the wind" Fetched 2026-12-24.

[^3]: How we measure wind, Met Office. <https://www.metoffice.gov.uk/weather/guides/observations/how-we-measure-wind>. "a vane consisting of a thin horizontal arm carrying a vertical flat plate at one end with its edge to the wind" Fetched 2026-12-15.

[^4]: How we measure wind, Met Office. <https://www.metoffice.gov.uk/weather/guides/observations/how-we-measure-wind>. "is reported from where the wind is blowing" Fetched 2026-12-15.
