# 🚲 Balance bike stopping distance

Ages 4–12 with an adult present throughout, about 30 minutes outdoors. How far past a brake line does a child on their own balance bike or bicycle stop on dry tarmac, and how far on mown grass? The child rides the same 5 m run-up with the same three pushes on each surface, stops at the line and paces out the stop heel to toe. The [felt brake](../felt-brake/README.md) adds rubbing to a toy car on a ramp. Here the child is the vehicle and the brake, and feels the surface through their own shoes and wheels. [Boot grip](../boot-grip/README.md) tilts a board to find when a sole slips, and [pace distance](../pace-distance/README.md) calibrates a walking step. This lab only borrows counting steps as a measure.

## 🧪 Family trial

Choose a closed, flat area away from traffic, such as a traffic-free yard or an empty court with a mown lawn beside it. Check the rules of the place and the weather first. Stop when the ground is wet or icy, on any slope, or when other people, dogs or vehicles come near. An adult stays with the child the whole time. The child wears a helmet and sturdy closed shoes on every ride.

Supplies: bright pavement chalk, the child's own balance bike or bicycle, a helmet, sturdy closed shoes, four empty plastic bottles (or four shoes), a 5 m tape measure and a pencil for the table.

1. Put on closed shoes and the helmet and fasten the strap. An adult measures 5 m with the tape on the tarmac and again on the grass while the child holds the start. Keep at least 5 m free past the end of each lane and about 2 m free on each side.
2. The child draws a chalk start line and a chalk brake line on the tarmac at the two ends of the tape. Chalk does not show on grass, so stand two bottles at the start and two at the brake line there. Put the tape away before any ride and the chalk in a pocket.
3. Predict in heel-to-toe steps where the front wheel will stop on each ride and write the three guesses in the table. Put the front wheel on the start line. Push off three times with the feet, lift the feet and roll to the brake line. On a balance bike, put both feet down at the line and stop. The shoes are the brake. On a bicycle with brakes, brake gently with the rear brake only and never pull the front brake hard.
4. A balance bike has no stand, so mark the stop before leaving it. Hold the handlebar with one hand and lay the chalk beside the point where the front tyre touches the ground. Lay the bike aside.
5. Put a heel on the brake line and walk heel to toe to the chalk, counting the steps. End with the step that reaches the chalk. For the 7–9 challenge, measure from the line to the chalk in centimetres. Let the same person count every ride.
6. Ride on tarmac, then on grass, then on tarmac again. The repeat shows how much two rides of the same setting differ.

**Who does what.** The adult chooses the place with the child, measures the two lanes and stays present. The child marks, rides, brakes, marks the stop and counts. A younger helper stands beside the adult, away from the lane, and calls “Stop!” at the brake line. If a small rider stops before the line on grass, move the start to about 3 m from the brake line on both surfaces, so the comparison stays fair.

**Fair test and its limits.** The surface is the only planned change. The bike, rider, shoes, 5 m run-up, three pushes and the stopping moment at the line stay the same. Grass also slows the bike during the run-up, so the child arrives at the line a little slower there. The lab compares the whole ride from the same start on each surface. It does not separate the run-up from the stop. Any difference smaller than one heel-to-toe step can come from the rider, so repeat each surface before drawing a conclusion.

**Why it stops.** The moving bike and rider carry energy of motion. When the feet touch the ground, the soles rub against it and the rubbing takes that energy away, so the bike slows over a distance. On grass the tyres also press into the soft ground, which takes energy from the rolling wheels as well. Whether the shoes grip grass better or worse than tarmac, and which stop is shorter, is for the child to measure. The card names the causes, not the result. A faster arrival needs a much longer stop, because the energy of motion grows with the square of the speed (work–energy theorem, as in Halliday, Resnick and Walker, *Fundamentals of Physics*). The third age challenge therefore offers other sturdy shoes or fewer pushes, never more speed.

**Safety.** These rules are repeated on the card and the picture guide. Ride only in a closed, flat area away from traffic and slopes. Wear a helmet on every ride and sturdy closed shoes, because the feet do the braking. An adult is present for the whole activity. Check local rules and the weather, and stop in the wet, on ice or when others come near. With a bicycle, use gentle rear braking only. The helmet is a rule for every ride in this lab.

**Estimated budget.** Chalk costs about CZK 30–50. The bike, helmet, shoes, bottles and tape measure are the family's own or borrowed. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/balance_bike_stop.py) reads [centimetres](dimensions.yaml). It lays out a tarmac lane and a grass lane, each with a 500 cm run-up and a 500 cm free stop zone, and places a 12-inch balance bike with its front tyre on the start line on tarmac. Chalk lines mark the tarmac and four bottles mark the grass. Running `make model balance-bike-stop` measured:

| Check                                  | Measured                                | Requirement                                    |
| -------------------------------------- | --------------------------------------- | ---------------------------------------------- |
| Site length (cm)                       | 1400                                    | Run-up, stop zone and 200 cm at each end       |
| Tarmac strip and lawn strip width (cm) | 550 each                                | 150 cm lane and 200 cm clear on each side      |
| Bike length (cm)                       | 86                                      | Wheelbase 56 cm plus one 30 cm wheel           |
| Seat and handlebar height (cm)         | 38 and 55                               | Handlebar above the seat                       |
| Handlebar clearance to lane edge (cm)  | 52 each side                            | At least 40 cm                                 |
| Run-up for 3 pushes of 100 cm (cm)     | 500                                     | At least 386 cm (bike length and three pushes) |
| Tape against run-up and stop zone (cm) | 500, 500 and 500                        | The tape covers either length                  |
| Heel-to-toe steps over the stop zone   | 31 at 16 cm feet, 21 at 24 cm feet      | One step resolves about 16–24 cm               |
| Tyres on the ground                    | Both touch within 0.05 cm, 30 cm across | Both wheels stand on the lane                  |

The two lanes sit 550 cm apart between centres, so their 200 cm side margins meet without overlapping. The opening view shows the bike laid down with its front wheel at the start line, so it gives no hint of either stop. The model checks the bike upright and then rests it on both tyres and one handlebar grip, because a balance bike has no stand.

The checks establish static fit of the site, the bike and the measuring tape. Speeds, rolling resistance on grass, shoe grip on each surface, the stopping distances and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- Shoes rubbing the ground slow a bike because friction opposes the motion of surfaces that rub.[^1]
- A bicycle brake slows the bike by adding friction at the wheel.[^2] This supports the card line that on a bicycle the brake does what the shoes do.
- Loose sand can make a pushchair harder to push.[^3] A study reviewed in the wheelchair literature found higher forces and torques on grass when starting to roll.[^6] That result concerns a wheelchair starting from rest. This activity compares where a balance bike stops on grass and tarmac.
- A child wears a helmet on every ride, because a fall cannot be predicted.[^4]
- A faster arrival needs a much longer stop because the energy of motion grows with the square of the speed.[^5] The source gives the kinetic energy formula; the longer stop is the consequence the README draws from it.

## 📝 Changelog

- **v3.1** — Clarify the supplies, steps 2 and 4 and building steps 3 and 7. Redraw the troubleshooting pictures, the walkthrough and building pictures 3, 6 and 7.
- **v3.0** — Add a simpler start and a link to *Wheel size test*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Balance bike stopping distance* and revise the trial heading.
- Source rolling resistance in sand and rough grass.
- **v1.0** — Introduce *Balance bike stopping distance* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, 6.2 Friction, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "Friction is a force that opposes relative motion between systems in contact." Fetched 2026-12-15.

[^2]: Science of Cycling: Braking, Exploratorium. <https://annex.exploratorium.edu/cycling/brakes1.html>. "they increase the amount of friction (usually on the wheel) allowing the rider to slow or stop." Fetched 2026-12-15.

[^3]: Rolling resistance on sand, Burns, Balmforth and Hewitt, University of British Columbia and University of Oxford (Proceedings of the Royal Society A). <https://personal.math.ubc.ca/~njb/Research/rollit.pdf>. "sandy surfaces often present substantial difficulties to wheeled vehicles" Fetched 2026-12-15.

[^6]: Scoping review of the rolling resistance testing methods and factors that impact manual wheelchairs, P. A. Ott and J. L. Pearlman, table 15, hosted by the U.S. National Library of Medicine. <https://pmc.ncbi.nlm.nih.gov/articles/PMC7863146/>. "Greater forces and torques were found on grass, interlocking pavers, and the ramp." Fetched 2026-12-16.

[^4]: How to Get Your Child to Wear a Bicycle Helmet, American Academy of Pediatrics (HealthyChildren.org). <https://www.healthychildren.org/English/safety-prevention/at-play/Pages/How-to-Get-Your-Child-to-Wear-a-Bicycle-Helmet.aspx>. "It's important to wear a helmet on every ride." Fetched 2026-12-15.

[^5]: University Physics Volume 1, 7.2 Kinetic Energy, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/7-2-kinetic-energy>. "The kinetic energy of a particle is one-half the product of the particle’s mass m and the square of its speed v" Fetched 2026-12-15.
