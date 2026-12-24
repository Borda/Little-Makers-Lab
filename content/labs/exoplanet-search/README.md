# ✨ Planet hunt

## 🧪 Family trial

For ages 7–12. Ask which stars dim again after the same number of days each time. Work at a well-lit indoor table with the card, one sheet of paper and a pencil. Each row of cards represents one fictional star, sampled once on each of seven days. The number is the day, a small dark star marks a weaker reading and a large gold star a brighter one. The child first writes yes or no for each star in the table. On the sheet, write A, B and C one below the other with the days 1 to 7 in order, then circle the days with a small star. Hop a finger from circle to circle over every day and count the hops, not the days. Each star gives two gaps. Adults may read the digits aloud. A row with other than three circles was copied wrongly, so write that row again.

Allow about 20 minutes and CZK 0–10 for a sheet of paper. Reuse a pencil and view the page on screen if printing is inconvenient. No telescope, lamp or purchases are needed.

## 📐 Geometry

The [model](scripts/exoplanet_search.py) lays out three rows of seven 2.45 × 2.85 cm cards using the [dimensions and fictional records](dimensions.yaml), with 0.35 cm gaps across and 0.55 cm between rows. A white letter card of the same size starts each row. The model checks one observation per day and three dim days per star. The gaps between dim days are 3 and 3 days for A, 2 and 4 for B, and 2 and 2 for C. If A and C keep their rhythm, they next dim together on day 10. This tests the data and the card layout. Printed readability and family use need a physical trial.

## 💡 Science

When a planet passes between us and its star, it blocks some of the starlight. If the geometry stays the same, this transit recurs each orbit. Equal intervals between dips suggest a candidate for follow-up. Other events can mimic this pattern. The activity uses two deliberately simplified brightness levels with complete coverage. The symbols mark levels of light: the star itself does not shrink.

## 🔬 Checked science

- A planet passing in front of its star dims the starlight very slightly.[^1]
- Dips of the same size that repeat on a regular schedule may indicate a planet, and the gap between dips is its orbital period. The source says "may": the pattern is a candidate, not proof.[^2]
- Not every dip comes from a planet: a companion star, asteroids or dust can also make a regular dip. The card uses only two brightness levels and complete data, which real surveys do not have.[^3]
- The real dip is far smaller than the card's brightness symbols suggest. NASA compares it to an ant crossing in front of a massive searchlight.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Eclipse model*. Set the suggested age to 7–12 instead of 7–13. Redraw the illustrations in the shared style. Revise the question, steps, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Planet hunt* and revise the trial instructions.
- **v1.1** — Add checked NASA sources for the dip and the ant-in-searchlight comparison.
- **v1.0** — Introduce *Planet hunt* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: What's a Transit?, NASA Science. <https://science.nasa.gov/exoplanets/whats-a-transit/>. "the planet passing in front of its star ever so slightly dims its light." Fetched 2026-12-15.

[^2]: How Do You Find and Confirm a Planet? 10 Things About the Search for Exoplanets, NASA Science. <https://science.nasa.gov/universe/exoplanets/how-do-you-find-and-confirm-a-planet-10-things-about-the-search-for-exoplanets/>. "If the star’s light lessens by the same amount on a regular basis -- for example, every 10 days -- this may indicate a planet". Fetched 2026-12-15.

[^3]: How Do You Find and Confirm a Planet? 10 Things About the Search for Exoplanets, NASA Science. <https://science.nasa.gov/universe/exoplanets/how-do-you-find-and-confirm-a-planet-10-things-about-the-search-for-exoplanets/>. "Not all dips in a star's brightness are caused by transiting planets." Fetched 2026-12-15.

[^4]: May's Night Sky Notes: How Do We Find Exoplanets?, NASA Science. <https://science.nasa.gov/solar-system/skywatching/night-sky-network/may2025-night-sky-notes/>. "If you can imagine trying to detect the dip in light from a massive searchlight when an ant crosses in front of it". Fetched 2026-12-15.
