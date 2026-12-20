# 🌿 Dew in the garden

Where do visible drops appear on either side of a garden table’s edge? Map three pairs of grass patches on one morning. This is a field observation for ages 4–12 with an adult. Allow an estimated 15 minutes once the site and conditions are suitable.

## 🧪 Family trial

Use an existing stable, solid-top table that has stood overnight on a short, even lawn. Check garden access, local rules and weather. Choose a clear, calm night without rain, fog, sprinklers or watering. Work in daylight before direct sunshine reaches either row. The adult should stay beside the child on a firm, dry path with a clear view of the lawn. If the surface is slippery or the weather turns, go inside and try another morning. Keep the table in place and take the map and pencil home.

1. Predict whether the covered row will have drops. Draw the front edge of the tabletop across the paper. Put the sheltered row above the line and the open row below.
2. Compare equal palm-sized areas equally far from the edge on matching grass. Look from the same dry spot without brushing the blades. In each pair, look for visible drops under the table and in the open.
3. Draw a drop or a zero in every cell. Younger children can point while the adult records. Dot the wet patches on the map and trace any visible boundary. Leave out the boundary if there is none. All six patches can look dry.
4. Compare the prediction with the chart. An optional second look after 15 minutes uses the same sites. Note any new sunshine or wind.

The three pairs sample one lawn on one morning. The table may also change air movement or drip onto the grass. Skip patches affected by drips. Seeing drops alone cannot establish their source, the grass temperature or the amount of water present.

## 📐 Model and cost

The [model](scripts/garden_dew.py) uses [example dimensions](dimensions.yaml) in centimetres. The solid top measures 150 × 72 cm and stands 68 cm above the ground. All four feet meet the lawn and the legs meet the underside of the top. The three pairs passed the mesh checks in `make model garden-dew`. Each pair has two unobstructed 10 × 10 cm squares centred 25 cm either side of the front edge. The wire guides remain hidden in the render. The [drawing](drawings/cover.svg) marks these sites with rings to match the [paper map](drawings/map.svg). No physical markers or ruler are needed.

Estimated additional cost is CZK 0 with scrap paper, a shared pencil and a table already in the garden. No purchase is planned. The geometry check covers placement only. Dew formation, visibility from a dry path, the time estimate and child usability still need a family trial.

## 📚 Sources

- The [Met Office guide to dew](https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew) explains condensation on cool surfaces and why grass is a useful place to look for droplets.
- The [US National Weather Service notes on dew and frost](https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm) explain heat loss under clear skies. The comparison under a tabletop tests whether a local cover might change the pattern on this lawn.
- The [Health and Safety Executive on outdoor slips](https://www.hse.gov.uk/logistics/slips-trips.htm) identifies wet ground, frost and poor light as hazards. This is why the adult checks the route in daylight and the child stays on dry ground.

## 🔬 Checked science

- Dew forms when a surface cools below the dew point of the air next to it, and water vapour then condenses into droplets.[^1]
- On a clear night the ground loses heat to space, so grass gets cold.[^2]
- Clouds send heat back to the surface and slow that cooling.[^3] The source speaks of clouds, not tables, so "the table holds back some heat" is a simplified model, and the card's "often fewer drops" is the right strength.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Dew in the garden* and revise the trial instructions.
- **v1.1** — Add checked-science sources and clarify the table placement and the dew reason.
- **v1.0** — Introduce *Dew in the garden* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Dew, Met Office. <https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew>. "Dew forms when the temperature of a surface cools down to a temperature that is cooler than the dew point" Fetched 2026-12-15.

[^2]: Dew and frost development, National Weather Service (Houston/Galveston training page). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Clear skies allow for the maximum release of longwave radiation to space." Fetched 2026-12-15.

[^3]: Dew and frost development, National Weather Service (Houston/Galveston training page). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Cloudy skies will reflect and absorb while re-emitting longwave radiation back to the surface" Fetched 2026-12-15.
