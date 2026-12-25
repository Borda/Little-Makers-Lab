# 🚀 Straw rocket launch

## 🔍 Trial design

The child changes one thing, the front end of a paper tube. Both tubes come from the same strip of paper, 12 × 6 cm. One stays open. The child pinches the last centimetre of the other flat, folds it over and tapes it, so it becomes 11 cm long. Each tube then gets the same blue papers. One 12 × 4 cm paper, folded in half round the tail, makes two fins of double paper. One 6 × 3 cm paper is a folded blunt nose on the closed tube and a wrapped collar on the open one, so both rockets start with the same amount of paper and differ at the front end. The trimmed nose corners and the tape on the tip leave a small difference in weight. The open tube goes first, and then the closed one with the same aim and an equally hard puff. The dot table holds one guess and two rounds. The child chooses the direction in which the planet lies.

The taped fold closes the tube on its own, so the closed tube can fly before the blue papers go on. This is the simpler start. The papers hold the tail and the tip in shape when the tubes are handled and launched again. The glue covers the whole inside of each paper, and the paper is folded before the glue goes on. A short trim after gluing makes both halves match.

The adult cuts the papers and rolls both tubes round a pencil 8 mm thick. A straw 6 mm wide then has about 2 mm of play. If a tube sticks, roll it again more loosely. If the closed tube hardly moves, press its tip flat and tape it again, because air may be leaking. Thicker straws need a thicker pencil or pen.

The child holds the straw, not the tube, and keeps the straw still. Kneeling keeps the child in one place with the straw in the mouth. Everyone uses their own straw. The nose is flat paper with a front edge about 1.8 cm wide and no hard insert, but it could still hurt an eye, so nobody launches at people, animals or straight overhead, and nobody stands in front of the rocket. The child fetches a tube only after taking the straw out of the mouth. Rest after three puffs.

The space ahead should be at least 4 m long. The two older challenges measure how far the tube flies, so the cushion goes out of the way first. We expect the closed rocket to fly about 1 to 3 m and the open one to drop close to the straw. The blue papers nearly double the weight of the tube, so the flight may be shorter than with a bare tube. These distances, the effect of a slanting aim and the effect of flat or bent fins are our expectations, unable to verify here. No family has tried the activity yet. A trial must confirm that a child of 4 can fold and tape the tip tightly enough, glue and trim the papers, and see the difference at the first or second try.

Estimated consumables CZK 0–10. Allow about 25–45 minutes for ages 7–12, an estimate. The child cuts the papers and rolls the two tubes in about 8 minutes, then needs about 3 minutes for the tip, 5 for the nose and collar, 9 for the fins and windows and 6 for the launches.

## 📐 Geometry

Run `make model straw-rocket` from the repository root. The model checks the 0.2 cm gap between tube and straw, two or more layers of paper, a closed tube of 11 cm and an open tube of 12 cm. The straw is 20 cm long and reaches 8 cm into the closed tube, short of the flattened tip. The remaining 12 cm leave room for the lips and a child's fist. The fins are 5.5 cm wide and end level with the back of the tube. The model also checks a glued edge of at least 0.5 cm beside the tube under the nose, cuts at least 0.2 cm clear of the tube, a nose at least 1.5 cm wide, a collar that wraps twice and windows clear of the blue papers. Each rocket holds about 1.1 g of paper before trimming, calculated for 80 g/m² paper. The model says nothing about air or flight.

## 🔬 Checked science

- The breath enters the tube, meets the sealed tip and is turned back.[^1] The air pushes on the rocket as its direction changes.[^2] In an open tube nothing seals the front, so the breath can leave there. That last step is our inference from the same passage.
- A real rocket pushes gas out of its back and the gas pushes the rocket forward.[^3] In the lab the push comes from the breath and ends when the tube leaves the straw.
- Folding the end over and taping it is a sealing method from NASA,[^4] and so is the warning about eyes.[^5]
- Holding the straw and not the paper comes from a university lesson for the same launch.[^6]

## 📝 Changelog

- **v2.0** — Turn both tubes into rockets with glued double-paper fins, a blunt paper nose on the closed one and a matching collar on the open one. Add a four-step picture guide and bent fins as the oldest challenge. Update the time, model and drawings. Set the time to 25–45 minutes. Set the ages to 7–12.
- **v1.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v1.0** — Introduce *Straw rocket launch* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: [Purdue Space Day, Straw Rockets](https://engineering.purdue.edu/PurdueSpaceDay/about/education/Straw%20Rockets.pdf): "since the rocket is sealed at the top by the nosecone, the air is deflected down and around the sides of the rocket." Fetched 2026-12-24.

[^2]: [Purdue Space Day, Straw Rockets](https://engineering.purdue.edu/PurdueSpaceDay/about/education/Straw%20Rockets.pdf): "since the rocket exerts a force on the air, the air must exert a force on the rocket." Fetched 2026-12-24.

[^3]: [Purdue Space Day, Straw Rockets](https://engineering.purdue.edu/PurdueSpaceDay/about/education/Straw%20Rockets.pdf): "So the rocket pushes the gases down, and the gases push the rocket up." Fetched 2026-12-24.

[^4]: [NASA Glenn Research Center, Paper Rockets](https://www.grc.nasa.gov/WWW/K-12/rocket/TRCRocket/paper_rocket.html): "just fold over one end of the tube and seal it with tape." Fetched 2026-12-24.

[^5]: [NASA Glenn Research Center, Paper Rockets](https://www.grc.nasa.gov/WWW/K-12/rocket/TRCRocket/paper_rocket.html): "Be careful not to aim the rocket towards anyone because the rocket could poke an eye." Fetched 2026-12-24.

[^6]: [TeachEngineering, Strawkets and Thrust](https://www.teachengineering.org/activities/view/cub_rockets_lesson03_activity1): "holding onto the straw, not the paper part of their strawket". Fetched 2026-12-24.
