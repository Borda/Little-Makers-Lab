# 🖐️ Mechanical hand

Can an opposing thumb change how often four folding fingers lift a paper ball? The separate string-finger activity asks which joint bends first. Here the child operates a whole grip and counts successful lifts with the same four fingers in both conditions.

## 🧪 Family trial

Use a clear indoor table. The adult holds the two sides of the palm level above the centre of one soft 6 cm paper ball. Pull the four finger strings evenly to first light resistance. Leave the thumb straight in A and draw it towards the ball with the other hand in B. Keep the same operators, start position and 2 cm lift. Count a success if the ball stays clear of the table for a count of two. Alternate A and B three times, restoring the shape of the same sheet before each attempt. Compare the two totals out of three. Pull force, ball deformation and practice remain possible sources of variation.

Allow 60–90 minutes for ages 10–12 with an adult. Estimate CZK 20–60 for the amounts used with a reused cereal box, paper, string, straw, tape and bands. Borrow household scissors, a ruler, pencil, awl and cutting board. Allow up to CZK 500 per tool if needed. These are planning estimates. No purchase prices or family results have been recorded.

## 📐 Geometry

Run `make model mechanical-hand`. The [measurements](dimensions.yaml) drive the [scene](scripts/mechanical_hand.py) and [print pattern](scripts/hand_parts.py). Four 1.5 cm fingers sit on a 2 cm pitch opposite a 3 cm thumb. Each has two 3 cm segments and three 1 cm straw guides. A 0.1 cm string fits a 0.4 cm bore and a 0.3 cm exit. In the flat pose the anchor centres are 6 cm apart on the back of each digit.

The evaluated card and straw meshes were checked against a nominal 6 cm sphere centred 3.37 cm from the palm plane. The table is tangent to the far side of the sphere. The flexed segment directions are 81° and 111° from the palm plane. Adjacent fingers stayed 0.500 cm apart in all three poses.

| Pose                       | Opposing card gap (cm) | Minimum ball clearance (cm) | Minimum table clearance (cm) |
| -------------------------- | ---------------------: | --------------------------: | ---------------------------: |
| Open                       |                  7.000 |                       0.238 |                        5.870 |
| A · Fingers bent           |                  6.399 |                       0.209 |                        0.593 |
| B · Fingers and thumb bent |                  5.797 |                       0.060 |                        0.593 |

These are approach poses before squeezing. The thumb hinges opposite the fingers, simplifying a human thumb's range of motion. The clearances exclude tape, strings, elastic and paper wrinkles. The opening scene shows the loose ball beside the open model. Only geometry has been checked. Check the printed 5 × 5 cm square at 100%, then test fold stiffness, string friction, elastic return, grip and child use in person.

## 📚 Sources and precautions

- [InformedHealth, How do hands work?](https://www.ncbi.nlm.nih.gov/books/NBK279362/) describes opposing the thumb, muscle action and the paths of flexor and extensor tendons. A relaxed strip on the back assists reopening in this model. Human fingers use muscles and tendons for extension.
- [Science Buddies, Make a Robot Hand Using Drinking Straws](https://www.sciencebuddies.org/science-fair-projects/project-ideas/Robotics_p001/robotics/drinking-straw-robot-hand) illustrates string-driven flexion. This design folds a single piece of card, uses separate short guides and routes each string through the palm to enable the thumb comparison.
- [American Academy of Ophthalmology, Children’s Eye Injuries](https://www.aao.org/eye-health/symptoms/injuries-children) identifies risks from sharp tools and rubber bands. The adult alone pierces the card on a thick board and cuts relaxed bands. Keep faces away and stop for fraying, tearing or loose tape. Lower the palm and ease off tension slowly.
- [Health Canada, Safety tips for specific toy types](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html) covers small parts and cords. Keep scraps, strings and the model away from toddlers. Use loose ends without loops around fingers.

## 📝 Changelog

- **v1.0** — Introduce *Mechanical hand* with Czech and English instructions, printable illustrations and a 3D assembly model.
