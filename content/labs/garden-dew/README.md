# 🌿 Dew in the garden

A solid table stands on the lawn overnight. Where do drops appear in the morning, on the grass under it or in front of it? The child guesses on a paper map and checks three pairs of grass patches. This is a field observation for ages 4–12 with an adult. Allow an estimated 15 minutes: 5 for the map and the table in the evening, 10 for looking in the morning. The night is not counted.

## 🧪 Family trial

In the evening put a stable, solid-top table on a short, even lawn with its front edge about half a metre from a dry path. Check garden access, local rules and weather. Choose a clear, calm night without rain, fog, sprinklers or watering. Work in daylight before direct sunshine reaches either row. The adult stays beside the child on the firm, dry path with a clear view of the lawn. If the surface is slippery or the weather turns, go inside and try another morning. Keep the table in place and take the map and pencil home.

1. Draw the front edge of the tabletop across the paper. Put three circles for the sheltered row above the line and three for the open row below. Colour the circles where you expect drops.
2. Compare equal palm-sized areas two hands (25 cm) either side of the edge on matching grass. Look from the path, facing the table, without brushing the blades. In each pair, look for visible drops under the table and in the open.
3. Draw a drop or a zero in every cell. Younger children can point while the adult records. All six patches can look dry. Then try another night.
4. Compare the prediction with the chart. The oldest group looks again one hand from the edge and draws the dew boundary on the map if there is one.

The three pairs sample one lawn on one morning. The table may also change air movement or drip onto the grass. Skip patches affected by drips. Seeing drops alone cannot establish their source, the grass temperature or the amount of water present.

## 📐 Model and cost

The [model](scripts/garden_dew.py) uses [example dimensions](dimensions.yaml) in centimetres. The solid top measures 150 × 72 cm and stands 68 cm above the ground. All four feet meet the lawn and the legs meet the underside of the top. The three pairs passed the mesh checks in `make model garden-dew`. Each pair has two unobstructed 10 × 10 cm squares centred 25 cm either side of the front edge. The wire guides remain hidden in the render. Both openings show the table, the path 50 cm from its front edge and the empty A4 paper map. The [walkthrough](drawings/walkthrough.svg) marks one pair of sites. No physical markers or ruler are needed, because two child’s hands are about 25 cm. The [heat picture](drawings/heat.svg) shows heat leaving the open grass and partly returning under the table.

Estimated additional cost is CZK 0 with scrap paper, a shared pencil and a table already in the garden. No purchase is planned. The geometry check covers placement only. Dew formation, visibility from a dry path, the time estimate and child usability still need a family trial.

## 📚 Sources

- The [Met Office guide to dew](https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew) explains condensation on cool surfaces and names grass as a frequent place for dew.
- The [US National Weather Service notes on dew and frost](https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm) explain heat loss under clear skies. The comparison under a tabletop tests whether a local cover might change the pattern on this lawn.
- The [Health and Safety Executive on outdoor slips](https://www.hse.gov.uk/logistics/slips-trips.htm) warns that grass can become slippery when wet.[^4] This is why the child stays on the dry path.

## 🔬 Checked science

- Dew forms when a surface cools below the dew point of the air next to it, and water vapour then condenses into droplets.[^1]
- On a clear night the ground loses heat to space, so grass gets cold.[^2]
- Clouds send heat back to the surface and slow that cooling.[^3] The source speaks of clouds, not tables, so "the table sends some heat back" is a simplified model, and the card's "often fewer drops" is the right strength.
- Dew forms easily on grass and on car roofs, usually in calm weather.[^5]

## 📝 Changelog

- **v3.2** — Show an evening moon, lit on the right, in the second walkthrough picture.
- **v3.1** — Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Temperature at two heights*. Redraw the illustrations in the shared style. Revise the question, steps, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Dew in the garden* and revise the trial instructions.
- **v1.1** — Add checked-science sources and clarify the table placement and the dew reason.
- **v1.0** — Introduce *Dew in the garden* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^4]: Slips and trips in logistics, Health and Safety Executive. <https://www.hse.gov.uk/logistics/slips-trips.htm>. "Discourage people from taking shortcuts over grass or dirt which are likely to become slippery when wet." Fetched 2026-12-24.

[^1]: Dew, Met Office. <https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew>. "Dew forms when the temperature of a surface cools down to a temperature that is cooler than the dew point" Fetched 2026-12-15.

[^2]: Dew and frost development, National Weather Service (Houston/Galveston training page). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Clear skies allow for the maximum release of longwave radiation to space." Fetched 2026-12-15.

[^3]: Dew and frost development, National Weather Service (Houston/Galveston training page). <https://www.weather.gov/source/zhu/ZHU_Training_Page/fog_stuff/Dew_Frost/Dew_Frost.htm>. "Cloudy skies will reflect and absorb while re-emitting longwave radiation back to the surface" Fetched 2026-12-15.

[^5]: Dew, Met Office. <https://weather.metoffice.gov.uk/learn-about/weather/types-of-weather/temperature/dew>. "grass and the rooftops of cars are some of the most frequently seen examples. It usually forms during the calm weather" Fetched 2026-12-24.
