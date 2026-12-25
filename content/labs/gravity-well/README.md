# 🍊 Gravity well

Ages 4–12, about 20 minutes. An adult cuts and stretches the fabric, the child does the rest. How many times does a marble circle an orange resting in stretched fabric after a soft, a medium and a hard flick along the rim? The child flicks the marble from one start mark, counts the laps and compares three pushes. The [binary stars](../binary-stars/README.md) lab finds the balance point of two bodies and the [satellite track](../satellite-track/README.md) lab follows the turn of the Earth under a path. Neither lets the child see a pull bend a moving body into a curve, which is the question here.

## 🧪 Family trial

Use a kitchen table with a towel under the bowl, which slows a marble that leaves the fabric. Provide a bowl about 25 cm across and at least 11 cm deep, an old pair of tights that gives a piece of at least 35 × 35 cm (or lycra), a big rubber band, a 3 cm strip of tape, one orange about 8 cm across, one marble about 16 mm across, scissors for the adult and a pencil.

1. An adult cuts the legs off the tights, cuts one layer of the top part from top to bottom, opens it flat and cuts 3 cm of tape. The child lays the bowl on the fabric to see that it shows all round.
2. The adult stretches the fabric over the bowl and pulls the band to 2 cm below the rim.
3. The child puts the orange in the middle, presses it gently and lets go. An orange that bounces hangs clear of the bottom.
4. The child sticks the tape on the fabric from the rim towards the orange and tallies three guesses in the table.
5. The child holds the marble on the tape with two fingers, flicks it softly along the rim and writes a tally mark each time it passes the tape again. A marble that flies out gets a cross and is found at once.
6. Repeat with a medium and a hard flick, always from the tape.

The same flick strength gives slightly different counts, so repeat each flick before drawing conclusions. A loose or wrinkled fabric, a worn-out band or an orange pressed on the base changes the path. The flick is judged by feel, so the numbers are for the child to compare, not to measure.

**Why it curves.** The marble keeps going in the direction it was flicked, but the slope keeps turning it towards the orange. A fast marble gets further round before it drops in, so it makes more laps. Newton described the same idea with a cannonball fired from a mountain, which circles the Earth if it is fast enough (*A Treatise of the System of the World*).

**Where the model stops.** The fabric shows the pull and nothing else. On the fabric the pull comes from the dip, and the marble rolls because the Earth pulls it down the slope. In space no fabric exists: gravity acts on a body directly and in every direction, and nothing slows the Moon, so it keeps circling. The marble rubs on the fabric and loses speed, so it always ends at the orange. A real planet loses almost none and keeps its orbit. The card says so and keeps the Moon as the everyday example. Reading the fabric as space bending is a different model that this card does not teach.

**Safety.** Marbles are small parts. Keep them away from children under 3 and count them after the test. Only the adult cuts the tights and stretches the fabric. Stand the bowl on a towel to slow a marble that flies out, and find it at once. US rules (CPSC, 16 CFR 1500.19) require a cautionary statement on marbles intended for children three years or older. Keeping them from children under 3 is a precaution that goes with it.

**Estimated budget.** Allow about CZK 50 for a bag of marbles, a rubber band and tape. Reuse the old tights, the bowl, the orange and the towel. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/gravity_well.py) reads [centimetres](dimensions.yaml). Running `make model gravity-well` measured the following.

| Check                                     | Result                                              |
| ----------------------------------------- | --------------------------------------------------- |
| Bowl                                      | 25 cm across the rim, 11 cm deep, 0.4 cm wall       |
| Fabric needed from the middle to the band | 15.0 cm                                             |
| Fabric reached by a 35 cm square, stretch | 22.8 cm with the design stretch of 1.3 (estimated)  |
| Orange                                    | 8 cm across, 2.75 cm above the inside of the base   |
| Top of the orange above the rim plane     | 0.15 cm                                             |
| Marble start, from the middle of the bowl | 11 cm, 0.70 cm from the rim, 6.2 cm from the orange |
| Slope under the marble at the start       | 12.0 degrees                                        |

The fabric is a design profile: it falls steeply near the orange and flattens towards the rim, with a 6.5 cm dip. It imitates a loaded sheet and was not measured on real tights. The stretch of 1.3 is an estimate. The opening shows the marble waiting on the towel, because it cannot rest on the slope by itself. The start on the tape is checked in the model. The checks establish static fit. The path of the marble, the number of laps, friction on the fabric and the completion by a child need a physical trial. No motion simulation or family results are recorded.

## 🔬 Checked science

- A body keeps moving in a straight line at the same speed unless a force changes it, so the flicked marble goes on in its direction until the slope turns it.[^1]
- Earth's pull holds the Moon in orbit by the same gravity that pulls an apple down, and gravity is a pull between masses with no fabric needed. This is where the fabric model stops: the fabric shows the pull but is not how gravity works.[^2][^3]
- A faster cannonball goes farther before it lands, and a fast enough one falls all the way round Earth, which is why a faster marble can make more laps. The card's marble also loses speed to rubbing, which a real orbit does not.[^4]
- High above Earth the air is so thin that it slows an orbiting body only a little.[^5] The page speaks of spacecraft about 150 km up, not of the Moon, and the card does not state this claim; the Moon is its everyday example.
- US rules require a cautionary statement on marbles intended for children three years or older. The card's advice to keep marbles from children under 3 is a precaution that goes with this label, not a quotation from it.[^6]

## 📝 Changelog

- **v3.1** — Clarify step 2 and building steps 1 and 3. Correct the English wording of the question and the explanation. Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Binary star dance*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Gravity well* and revise the trial instructions.
- **v1.0** — Introduce *Gravity well* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Chapter 3: Gravity & Mechanics (page two), NASA Science, Basics of Space Flight. <https://science.nasa.gov/learn/basics-of-space-flight/chapter3-2/>. "Every body continues in a state of rest, or of uniform motion in a straight line, unless it is compelled to change that state". Fetched 2026-12-15.

[^2]: Planetary Motion: The History of an Idea That Launched the Scientific Revolution (page two), NASA Earth Observatory. <https://earthobservatory.nasa.gov/features/OrbitsHistory/page2.php>. "the orbit of the Moon around the Earth or an apple falling from a tree, followed the same basic principles." Fetched 2026-12-15.

[^3]: Chapter 3: Gravity & Mechanics (page one), NASA Science, Basics of Space Flight. <https://science.nasa.gov/learn/basics-of-space-flight/chapter3-1/>. "Gravitation is the mutual attraction of all masses in the universe." Fetched 2026-12-15.

[^4]: Chapter 3: Gravity & Mechanics (page four), NASA Science, Basics of Space Flight. <https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4/>. "the cannonball goes much faster, and so much farther that it just never has a chance to touch down." Fetched 2026-12-15.

[^5]: Chapter 3: Gravity & Mechanics (page four), NASA Science, Basics of Space Flight. <https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4/>. "At that altitude, the atmosphere is so thin that it doesn't present much frictional drag to slow you down." Fetched 2026-12-15.

[^6]: 16 CFR 1500.19, U.S. Consumer Product Safety Commission, published by the U.S. Government Publishing Office. <https://www.govinfo.gov/content/pkg/CFR-2024-title16-vol2/xml/CFR-2024-title16-vol2-sec1500-19.xml>. "Any marble intended for children three years of age or older shall bear the following cautionary statement". Fetched 2026-12-15.
