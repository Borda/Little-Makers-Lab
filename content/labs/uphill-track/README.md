# ⚽ Uphill track

Compare how high the same ball climbs on its first pass after release from 3, 5 and 7 cm. Read both heights from the same marks, 1 to 7 cm, on the tabs of the two sides. The [loading ramp](../loading-ramp/README.md) compares the starting pull on three ramps, and the [marble diverter](../marble-diverter/README.md) compares routes. This lab uses one fixed path to connect a rolling ball's release and return heights.

## 🧪 Family trial

Use smooth, flexible card, such as a cut strip of A3 drawing card. Cut the 42 × 14 cm strip from an A3 sheet in advance. The child draws the lines, the adult snips them and the child folds the tabs. Use a smooth, lightweight play ball 5 cm in diameter. Run the trial on a clear indoor floor. Tape the ends to two stable stacks 38 cm apart, press the middle down gently and slide the stacks together until it rests on the floor. The gap is then about 33 cm. Paper tape comes off book covers more easily, so test it on one spot first. If the ball leaves the track, stop, retrieve it and straighten the track.

Measure vertically from the floor to the track bed on each side. Draw each mark on the outside of the tab, from the fold straight up, so it can be read from the side. The bed height at the fold gives the number. The ball stands level with a mark when its middle lines up with that line, and then it touches the bed at that height. The far-side marks are a 1 cm scale, so record 0 if the ball turns around below the first mark. Release the same ball from rest for each run. Keep the track, supports and ball fixed. Allow about 40 minutes: 15 for marking, snipping and folding, 15 for the valley and its marks and 10 for the runs. Using a 6 cm release in the final challenge changes only the starting height.

Materials are estimated at CZK 10–30 for the card and tape, or less with scraps. There is no purchase requirement if the ball and other tools are at home or can be borrowed. These are planning estimates.

## 📐 Geometry

The [model](scripts/uphill_track.py) measured a 42 cm track with a 10 cm clear bed, two stacks 8 cm high and 2 cm of overlap on each support. The folded tabs are 2 cm high. The 5 cm ball cleared each rim by 2.50 cm. Measured deck contacts at the three starts were 3.00, 5.01 and 7.01 cm above the floor. The stacks stand 33.1 cm apart when the middle rests on the floor. The tabs stand square to the bed, so real ones overlap a little at the top of the valley. The static scene uses a circular sag as an illustration of the assembled curve. Card stiffness, whether the ball stays in the finished track and the actual heights reached need a physical trial.

## 📚 Sources

- [OpenStax, Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion) explains the conversion between gravitational energy and the energy of rolling motion. Slipping and air resistance can take energy out of mechanical motion. A compliant track and ball can also dissipate energy. The card asks children to judge the size of the difference from their own run.
- [U.S. Consumer Product Safety Commission, Child Safety Protection Act fact sheet](https://www.cpsc.gov/s3fs-public/282.pdf) identifies balls up to 44.4 mm in diameter as small balls for its choking-hazard guidance. The lab uses a 50 mm play ball in place of a marble.

## 🔬 Checked science

- A rolling object starts with only potential energy at the top and turns it into motion energy going down, and without friction the total energy stays the same.[^1][^2]
- Friction takes energy out of the motion as heat, so the ball climbs lower than its start.[^3] Air resistance and a soft card also take some, and the source does not say how much, so the card has the child compare the heights.
- A swing stops when nobody pushes it, because friction removes energy from its motion, usually as heat.[^5][^6]
- Balls up to 44.4 mm across count as small balls for children under 3, so the card uses a 50 mm ball.[^4]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Passing motion between balls*. Set the time to 40 minutes instead of 25. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Uphill track* and revise the trial instructions.
- **v1.1** — Reword the steps and reason on energy, add a walkthrough picture, and add checked-science sources.
- **v1.0** — Introduce *Uphill track* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, section 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "At the top of the hill, the wheel is at rest and has only potential energy." Fetched 2026-12-15.

[^2]: University Physics Volume 1, section 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "the total energy of a rolling object without slipping is conserved and is constant throughout the motion". Fetched 2026-12-15.

[^3]: University Physics Volume 1, section 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "In the absence of any nonconservative forces that would take energy out of the system in the form of heat". Fetched 2026-12-15.

[^5]: College Physics 2e, section 16.7 Damped Harmonic Motion, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-7-damped-harmonic-motion>. "To keep a child happy on a swing, you must keep pushing." Fetched 2026-12-24.

[^6]: College Physics 2e, section 16.7 Damped Harmonic Motion, OpenStax. <https://openstax.org/books/college-physics-2e/pages/16-7-damped-harmonic-motion>. "the non-conservative damping force removes energy from the system, usually in the form of thermal energy". Fetched 2026-12-24.

[^4]: Child Safety Protection Act fact sheet, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/282.pdf>. "(44.4mm) or less that is intended for use by children younger than 3 years of age is banned". Fetched 2026-12-15.
