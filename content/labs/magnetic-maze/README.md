# 🧲 Magnetic maze

Can you steer the same steel clip around a right-angle bend through corridors of three widths? The [magnet and clip lab](../magnet-layers/README.md) tests lifting through layers. This card tests steering through a fixed layer.

## 🧪 Family trial

Use smooth, thin card cut from a carton and draw three L-shaped corridors side by side. Keep each route's centre path 6 cm along its first leg and 3 cm along its second. Leave at least 1.5 cm along the path before the start dot and beyond the finish square. Draw the side lines 1, 1.5 and 2 cm on either side of the centre path. Put the equal-height books under the edges beyond the start and bend so that the open sides let you reach under the board.

Predict which widths will work. Put the same clip lengthwise at each start, guide it with the same face of the magnet just under the card and count a success only if it reaches the finish without touching either side line. Keep the board and books still. If the clip will not follow on a plain area of the board, check that it is attracted directly first, then try thinner, stiffer card for all three routes. Report a trial that cannot be run as such. In the University of Kentucky’s [Find the Paperclips](https://www.pa.uky.edu/sciworks/physicspettingzoo/Paperclips.htm), students move a magnet above cardboard to find hidden clips. Here the magnet moves underneath and the visible clip shows how accurately the child steers.

## 🧑 Safety and supplies

Work at a stable indoor table with an adult supervising. Borrow a large, weak, sealed classroom magnet if one is available. If the case is damaged or any part comes loose, stop. Keep the clip and magnet away from mouths and younger children. Seek immediate medical help if magnet ingestion is suspected. See [Health Canada magnet safety](https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html). Allow CZK 0 with borrowed and reused supplies. Age, time and cost are estimates.

## 📐 Geometry

The [model](scripts/magnetic_maze.py) checked a 26 × 24 cm board spanning two equal 5 cm supports with a 14 cm open gap between them. The 4 cm case fits below the card along each centre path. The finished 0.85 cm clip mesh leaves 1.15, 2.15 and 3.15 cm of total straight clearance in the three corridors. The fixture checks fit and placement. Attraction across the card, turning and child handling need physical trials.

## 🔬 Checked science

- A magnet can attract a paper clip through cardboard.[^1] The source hides the clips under the board. The maze puts the magnet underneath instead.
- A magnet attracts a steel paper clip.[^2]
- Friction opposes the motion of surfaces in contact, so the clip drags on the card.[^3] The source shows friction always opposes motion. That the clip therefore lags in a bend is the card’s simple model of the maze.
- The magnet’s pull gets weaker with distance, so more cards below make it harder to follow.[^4] The source varies the distance between a magnet and a paper clip. The cards set that distance in the maze.
- A swallowed magnet needs urgent medical help even without symptoms.[^5] The Health Canada page cited in the safety section opens in a browser but blocks scripted checks.

## 📝 Changelog

- **v3.0** — Add family play and discovery tasks to *Magnetic maze* and revise the trial instructions.

- **v2.0** — Refresh the sources and supporting notes for *Magnetic maze*.

- **v2.0** — Replace the new-bend challenge with a test of how many stacked cards the clip follows.

- **v1.0** — Introduce *Magnetic maze* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Find the Paperclips, University of Kentucky. <https://www.pa.uky.edu/sciworks/physicspettingzoo/Paperclips.htm>. "Using the magnet wand, students should attempt to find each paperclip hidden under the cardboard." Fetched 2026-12-15.

[^2]: Induced Magnetism, curriculum unit 99.07.04, Yale–New Haven Teachers Institute. <https://teachersinstitute.yale.edu/curriculum/units/1999/7/99.07.04/6>. "any small piece of iron or steel, is attracted to a magnet" Fetched 2026-12-15.

[^3]: Friction, College Physics 2e, OpenStax (Rice University). <https://openstax.org/books/college-physics-2e/pages/5-1-friction>. "Friction is a force that opposes relative motion between surfaces in contact." Fetched 2026-12-15.

[^4]: Range of the Magnetic Force, University of Kentucky. <https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm>. "The magnetic force gets weaker with distance." Fetched 2026-12-15.

[^5]: Fresh warning on dangers of swallowing mini toy magnets, Cambridge University Hospitals NHS Foundation Trust. <https://www.cuh.nhs.uk/news/fresh-warning-on-dangers-of-swallowing-mini-toy-magnets/>. "If you think your child may have ingested magnets, seek urgent medical attention even if they are well, with no symptoms." Fetched 2026-12-15.
