# 🚲 Wet wheel tracks

A child rides a balance bike through a narrow puddle, first straight on, then round a teddy, and draws the wet tracks the wheels leave. The only planned change is the path. Ages 4–12, about 20 minutes.

## 🧪 Trial design

- **Puddle.** Half of a 1500 ml bottle makes a puddle 86 cm long and about 18 cm wide, as long as a 12-inch balance bike. It wets most of the way round each 30 cm tyre. A shorter puddle leaves broken tracks. A narrow one lets the child walk the bike along with dry shoes beside the water, so no shoe prints cover the tracks.
- **Bend.** The teddy sits 3 child steps, about 150 cm, to the side of the end of the puddle where the bike rolls out. It marks the middle of the bend and is soft if someone rides into it.
- **Bikes.** A scooter works in the same way. A bicycle has a longer wheelbase, so its tracks lie farther apart. The child leads a pedal bike by the handlebars, because a tight turn on wet ground is harder to ride.
- **Answers.** The child draws one line for each track, first as a guess, then as a result. The second ride leaves the puddle in a new direction, so the first tracks do not hide it.
- **Water.** The main test uses one bottle. The second bottle serves a challenge. Refill for further rides.
- **Time.** About 5 minutes to choose the place and dress, 5 minutes for each ride with its puddle and drawing, and 5 minutes for the explanation.

**Safety.** Flat, dry paving away from cars and people, an adult beside the child, a helmet and closed shoes on every ride, walking pace only. Wet ground is slippery. Do not ride in rain or in frost, when the puddle could freeze.

**Limits.** A physical trial must confirm how long the tracks stay visible on different paving and how straight a young child rides. A wobble also separates the tracks a little on the straight ride. No family results are recorded. The parts are the family's own, so the estimated cost is CZK 0.

## 📐 Geometry

`make model wet-wheel-tracks` checks the puddle, the bend and the resting bike in [centimetres](dimensions.yaml).

| Check                                        | Measured | Requirement                        |
| -------------------------------------------- | -------- | ---------------------------------- |
| Part of the tyre wetted by the puddle (%)    | 91       | At least 85                        |
| Water in the puddle at 0.4 cm depth (litres) | 0.62     | Less than half of a 1500 ml bottle |
| Gap of the tracks, teddy at 150 cm (cm)      | 10.8     | At least 5                         |
| Gap of the tracks, teddy at 250 cm (cm)      | 6.4      | At least 5                         |

The gaps are measured between the middles of the tracks on a steady circle. The gap grows from zero over the first part of the bend. The opening shows the place before the first ride and no tracks.

## 🔬 Checked science

- The back wheels of a bus do not turn to the side, so they do not follow the path of the front wheels.[^1] In a bend they run closer to the kerb.[^2] This supports the short cut and the advice to stand back from the kerb.
- In the usual model of a bicycle, the frame always points along the path of the back wheel.[^3] On a circle, the radius of the front track R, the radius of the rear track r and the wheelbase L satisfy R² − r² = L².[^4] The model script uses this for the gap. A wider bend therefore gives a smaller gap.

## 📝 Changelog

- **v1.2** — Turn the front wheel and handlebar about one pivot. Lay the parked bike on its side. Move the bottles closer to the puddle in the opening picture.
- **v1.1** — Clarify step 3. Correct the English wording of the adult help and the challenges. Redraw the walkthrough.
- **v1.0** — Introduce *Wet wheel tracks* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [Official MTO Bus Handbook, Driving techniques, Ontario Ministry of Transportation](https://www.ontario.ca/document/official-ministry-transportation-mto-bus-handbook/driving-techniques): "The rear wheels of the vehicle do not pivot and so will not follow the same path as the front wheels." Fetched 2026-12-24.

[^2]: [Official MTO Bus Handbook, Driving techniques, Ontario Ministry of Transportation](https://www.ontario.ca/document/official-ministry-transportation-mto-bus-handbook/driving-techniques): "The off-track path of the rear wheels is closer to the curb than the path of the front wheels." Fetched 2026-12-24.

[^3]: [Tire track geometry: variations on a theme, S. Tabachnikov, Penn State University](https://arxiv.org/pdf/math/0405445): "the segment always remains tangent to the trajectory of its rear end point" Fetched 2026-12-24.

[^4]: [Tire track geometry: variations on a theme, S. Tabachnikov, Penn State University](https://arxiv.org/pdf/math/0405445): "a pair of concentric circles whose radii r and R satisfy R2 −r2 = L2." Fetched 2026-12-24.
