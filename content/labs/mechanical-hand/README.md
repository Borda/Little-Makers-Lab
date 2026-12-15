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
- [South Dakota State University Extension’s Robo Hand, p. 4](https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf) uses strings threaded through straw segments to move paper fingers. This design folds a single piece of card, uses separate short guides and routes each string through the palm to enable the thumb comparison.
- [American Academy of Ophthalmology, Children’s Eye Injuries](https://www.aao.org/eye-health/symptoms/injuries-children) identifies risks from sharp tools and rubber bands. The adult alone pierces the card on a thick board and cuts relaxed bands. Keep faces away and stop for fraying, tearing or loose tape. Lower the palm and ease off tension slowly.
- [Health Canada, Safety tips for specific toy types](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html) covers small parts and cords. Keep scraps, strings and the model away from toddlers. Use loose ends without loops around fingers.

## 🔬 Checked science

- Opposition is the thumb movement that touches the thumb tip to a fingertip, so the thumb can work against the fingers.[^1] The source defines the movement; that it helps hold a ball against the fingers is the standard reading of that movement and is not stated in these words. The model hinges the thumb opposite the fingers, a simplification.
- Flexor tendons connect forearm muscles to the finger bones and bend the fingers, as strings do in the model.[^2] Other tendons straighten the fingers, which the elastic bands imitate on the back of the hand.[^3] Rubber bands only imitate the return; a real hand straightens with muscles.
- Tongs act as levers, so a small movement of the fingertips makes the jaws move more.[^4] The source describes sugar tongs. The card's wording that kitchen tongs grip a potato from two sides is a plain description and needs no source.
- Rubber bands can cause eye injuries, so the model is kept away from faces.[^5] The publisher is a medical society, outside the strict allowed list; a government source for the same statement was not found.
- Long strings can wrap around a child's neck and cause strangulation, so strings are never wound around fingers or left near toddlers.[^6] (WebFetch only; curl cannot negotiate the page.)

## 📝 Changelog

- **v1.1** — Replace inaccessible sources for *Mechanical hand* and update the supporting notes.
- **v1.1** — Change the materials to two straws and 100 cm cord, and add checked-science sources.
- **v1.0** — Introduce *Mechanical hand* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.5 Types of Body Movements, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements>. "Opposition is the thumb movement that brings the tip of the thumb in contact with the tip of a finger." Fetched 2026-12-15.

[^2]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The flexor tendons are strong smooth cords that connect the muscles of the forearm to the bones in the fingers and thumb." Fetched 2026-12-15.

[^3]: Extensor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/_userfiles/pages/files/Patients/Conditions/extensor_tendon_injury_2.pdf>. "The extensor tendons are strong smooth cords that straighten the fingers by connecting the muscles of the forearm and hand to the bones" Fetched 2026-12-15.

[^4]: Levers, Ask a Physicist, University of Illinois Urbana-Champaign. <https://van.physics.illinois.edu/ask/listing/295>. "(When you use sugar tongs, a small movement of the fingertips makes the jaws of the tongs move a lot.)" Fetched 2026-12-15.

[^5]: Children’s Eye Injuries, American Academy of Ophthalmology. <https://www.aao.org/eye-health/symptoms/injuries-children>. "even things you think are safe can cause eye injury. These include paper clips, bungee cords, wire coat hangers, rubber bands and fishhooks" Fetched 2026-12-15.

[^6]: Safety tips for specific toy types, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html>. "Long cords, strings or ribbons can wrap around a child’s neck and cause strangulation." Fetched 2026-12-15.
