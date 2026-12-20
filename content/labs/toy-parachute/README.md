# 🪂 Toy parachute

Does a paper character stay in the air longer with a parachute? Compare its landing with a plain ball from the other half of the same sheet. The finish order gives a relative fall time. No stopwatch is needed.

## 🧪 Family trial

1. Scrunch the halves of an A4 sheet to about 5 cm across. Use the same character and the same reference for all three drops. Work indoors in still air above a clear floor. Keep both people standing on the floor.
2. Start both balls side by side at the child's waist. The child releases the plain ball and the adult releases the character on the same cue. Record which first touches the floor, allowing a tie. Redo a staggered release.
3. Attach four equal threads to a fully unfolded paper napkin and the character. Hold the napkin open at opposite edges with the threads taut. Match the bottoms of the balls again. Repeat twice, keeping the plain ball clear of the canopy. Stop if the threads tangle. Keep all threads away from babies and toddlers.
4. Compare the three predictions and finishes. Note any late opening, uneven release or tape failure. A short drop may be too close to call. The added paper, tape and threads also change the weight, so this tests the whole parachute.

Allow an estimated 25 minutes for ages 7–12 with an adult. Estimate CZK 5–20 in materials using scrap paper and household supplies. Borrow the ruler, marker and round-tipped scissors. No purchase or price check is assumed.

## 📐 Geometry

The [model](scripts/toy_parachute.py) checks two bare balls 5 cm high at the same starting level, then adds a curved napkin with four measured 25 cm edges. In this pose the corners sit 13.04 cm above the character's crown. All four threads reach the crown with 21 cm free and a nominal 2 cm at each end under tape. At the illustrative 24 cm centre spacing the plain ball clears the canopy by 9.86 cm. These are static [design dimensions](dimensions.yaml) and mesh checks. Tape grip, canopy opening, fall times, print and family use await trials.

## 💡 Sources

- [City College of New York](https://ditc.ccny.cuny.edu/designTasks/parachute/howParaWork/howParWork3.html) explains how a falling canopy produces drag.[^1] This version uses a square canopy, four suspension lines, paper balls and taped corners, with an adult holding the canopy open for a low drop.
- [CPSC toy safety guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Materials) covers cord entanglement and keeping strings away from young children. [NHS home safety advice](https://www.nhs.uk/conditions/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) informs the choice to avoid climbing on furniture.

## 🔬 Checked science

- Air pushes back against an object moving through it, and that push is drag, which slows the fall.[^1]
- A parachute's large cross-sectional area lowers its steady falling speed.[^2] The source describes a skydiver at steady speed. A waist-height drop may end before the canopy settles, so the card compares finishing order only and the README says a close finish may be a tie.
- Strings and cords on toys can strangle a young child, so the threads stay away from babies and toddlers.[^3]
- Crawling babies climb onto sofas and other furniture, which raises the risk of falling, so the card keeps everyone standing on the floor.[^4]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Toy parachute* and revise the trial heading.
- **v1.1** — Replace inaccessible sources for *Toy parachute* and update the supporting notes.
- **v1.1** — Add a checked-science section with sources on drag, falling speed and safety.
- **v1.0** — Introduce *Toy parachute* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Two Main Types of Parachutes and Their Parts, City College of New York. <https://ditc.ccny.cuny.edu/designTasks/parachute/howParaWork/howParWork3.html>. "a vertical drag force that opposes the direction of travel." Fetched 2026-12-15.

[^2]: 6.4 Drag Force and Terminal Speed, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-4-drag-force-and-terminal-speed>. "This terminal velocity becomes much smaller after the parachute opens." Fetched 2026-12-20.

[^3]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "Parents should never give young children toys with cords, strings, or straps that fit around the neck." Fetched 2026-12-15.

[^4]: Baby and toddler safety, NHS. <https://www.nhs.uk/conditions/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Once they learn to crawl, babies may try to climb onto things, such as sofas, which increases the risk of falling." Fetched 2026-12-15.
