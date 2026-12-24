# 🪂 Toy parachute

Does a paper character stay in the air longer with a parachute? Compare its landing with a plain ball from the other half of the same sheet. The finish order gives a relative fall time. No stopwatch is needed.

## 🧪 Family trial

1. Scrunch the halves of an A4 sheet to about 5 cm across. Use the same figure and the same plain ball for all three drops. Work indoors in still air above a clear floor. Keep both feet on the floor.
2. Hold the figure in one hand and the ball in the other, level at chest height. Let go of both together. Record which first touches the floor, allowing a tie. Redo a staggered release.
3. Tape four equal threads to the corners of an unfolded paper napkin, with their loose ends towards the middle. Stand the figure in the middle and tape the ends to its head one by one. Turn the parachute over so that the figure hangs below.
4. Pinch the middle of the napkin and let its corners hang loose. Line up the figure with the ball at chest height again. The hand holding the napkin is then about 40 cm higher, roughly level with the top of the head of a seven-year-old. Race twice. Stop if the threads tangle. Keep all threads away from babies and toddlers.
5. Compare the three predictions and finishes. Note any late opening, uneven release or tape failure. A short drop may be too close to call. The added napkin, tape and threads also change the weight. The challenge for ages 10–12 repeats the race with the same napkin bundled up and taped to the figure, so the weight stays the same and only the open area changes.

One child holds and releases both racers, so nobody has to match another person's timing. An adult clears the floor and keeps threads away from toddlers. Allow an estimated 25 minutes for ages 7–12. Estimate CZK 5–20 in materials using scrap paper and household supplies. Borrow the ruler, marker and round-tipped scissors. No purchase or price check is assumed.

## 📐 Geometry

The [model](scripts/toy_parachute.py) checks two bare balls 5 cm high at the same starting level, then adds a curved napkin with four measured 25 cm edges. In this pose the corners sit 13.04 cm above the character's crown. All four threads reach the crown with 21 cm free and a nominal 2 cm at each end under tape. At the illustrative 24 cm centre spacing the plain ball clears the canopy by 9.86 cm. The pose shows the open canopy in flight. At the start the napkin hangs closed from its middle and opens as it falls, which the model does not simulate. These are static [design dimensions](dimensions.yaml) and mesh checks. Tape grip, canopy opening, fall times, print and family use await trials.

## 💡 Sources

- [City College of New York](https://ditc.ccny.cuny.edu/designTasks/parachute/howParaWork/howParWork3.html) explains how a falling canopy produces drag.[^1] This version uses a square canopy, four suspension lines, paper balls and taped corners, released from chest height by its middle.
- [CPSC toy safety guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Materials) covers cord entanglement and keeping strings away from young children. [NHS home safety advice](https://www.nhs.uk/conditions/baby/first-aid-and-safety/safety/baby-and-toddler-safety/) informs the choice to avoid climbing on furniture.

## 🔬 Checked science

- Air pushes back against an object moving through it, and that push is drag, which slows the fall.[^1]
- A parachute's large cross-sectional area lowers its steady falling speed.[^2] The source describes a skydiver at steady speed. A chest-height drop may end before the canopy settles, so the card compares finishing order only and the README says a close finish may be a tie.
- Strings and cords on toys can strangle a young child, so the threads stay away from babies and toddlers.[^3]
- Crawling babies climb onto sofas and other furniture, which raises the risk of falling, so the card keeps everyone standing on the floor.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Windborne seeds*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Toy parachute* and revise the trial heading.
- **v1.1** — Replace inaccessible sources for *Toy parachute* and update the supporting notes.
- **v1.1** — Add a checked-science section with sources on drag, falling speed and safety.
- **v1.0** — Introduce *Toy parachute* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Two Main Types of Parachutes and Their Parts, City College of New York. <https://ditc.ccny.cuny.edu/designTasks/parachute/howParaWork/howParWork3.html>. "a vertical drag force that opposes the direction of travel." Fetched 2026-12-15.

[^2]: 6.4 Drag Force and Terminal Speed, University Physics Volume 1, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-4-drag-force-and-terminal-speed>. "This terminal velocity becomes much smaller after the parachute opens." Fetched 2026-12-20.

[^3]: Strings and Straps on Toys Can Strangle Young Children, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/5100.pdf>. "Parents should never give young children toys with cords, strings, or straps that fit around the neck." Fetched 2026-12-15.

[^4]: Baby and toddler safety, NHS. <https://www.nhs.uk/conditions/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Once they learn to crawl, babies may try to climb onto things, such as sofas, which increases the risk of falling." Fetched 2026-12-15.
