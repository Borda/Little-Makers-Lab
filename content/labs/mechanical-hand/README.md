# 🖐️ Mechanical hand

Can an opposing thumb change how often four folding fingers lift a paper ball? The separate string-finger activity asks which joint bends first. Here the child operates a whole grip and counts successful lifts with the same four fingers in both conditions.

## 🧪 Family trial

Use a clear indoor table. The adult holds the two sides of the palm level above the centre of one soft 6 cm paper ball. Pull the four finger strings evenly to first light resistance. Leave the thumb straight in A and draw it towards the ball with the other hand in B. Keep the same operators, start position and 2 cm lift. Count a success if the ball stays clear of the table for a count of two. Alternate A and B three times, restoring the shape of the same sheet before each attempt. Compare the two totals out of three. Pull force, ball deformation and practice remain possible sources of variation.

Allow 60–90 minutes for ages 10–12 with an adult. Estimate CZK 20–60 for the amounts used with a reused cereal box, paper, string, straw, tape and bands. Borrow household scissors, a ruler, pencil, awl and cutting board. Allow up to CZK 500 per tool if needed. These are planning estimates. No purchase prices or lift counts from the family have been recorded.

## 🔁 Family variants

The family reported tracing an adult hand on corrugated board, pulling with elastic and adding a handle. The guide keeps the cereal-carton template as the starting point for the thumb trial. Fit the optional wooden handle through the centre of the wrist edge, with the stick on the straw side and tape wrapped around the edge. The adult holds it in both settings while the child keeps a hand free for the separate thumb pull.

Fold two 2 × 6 cm strips cut from the same corrugated board, one along the flutes and one across them. Compare ease and visible damage at the same angle and after the same number of folds. Use the result for that piece of board. Before adding guides to a traced blank, check that its folded thumb reaches the same 6 cm ball from the side opposite the fingers. Hand shapes, flute directions and fold locations vary, so the template remains available if a traced blank cannot oppose the fingers.

On the original hand, put the same outside finger at the same marked table corner. Alternate smooth string and equally long smooth elastic cord three times, using the same guides, 5 mm of pull at the loose end after taking up slack, straight starting position and return band. Mark the fingertip height on adjacent card and check the return to the start in each trial. The trial compares these two pull lines under the same travel, with friction and stretch still able to differ. The elastic pull does not model active muscle contraction.

## 📐 Geometry

Run `make model mechanical-hand`. The [measurements](dimensions.yaml) drive the [scene](scripts/mechanical_hand.py) and [print pattern](scripts/hand_parts.py). Four 1.5 cm fingers sit on a 2 cm pitch opposite a 3 cm thumb. Each has two 3 cm segments and three 1 cm straw guides. A 0.1 cm string fits a 0.4 cm bore and a 0.3 cm exit. In the flat pose the anchor centres are 6 cm apart on the back of each digit.

The evaluated card and straw meshes were checked against a nominal 6 cm sphere centred 3.37 cm from the palm plane. The table is tangent to the far side of the sphere. The flexed segment directions are 81° and 111° from the palm plane. Adjacent fingers stayed 0.500 cm apart in all three poses.

| Pose                       | Opposing card gap (cm) | Minimum ball clearance (cm) | Minimum table clearance (cm) |
| -------------------------- | ---------------------: | --------------------------: | ---------------------------: |
| Open                       |                  7.000 |                       0.238 |                        5.870 |
| A · Fingers bent           |                  6.399 |                       0.209 |                        0.593 |
| B · Fingers and thumb bent |                  5.797 |                       0.060 |                        0.593 |

These are approach poses before squeezing. The thumb hinges opposite the fingers, simplifying a human thumb's range of motion. The clearances exclude tape, strings, elastic and paper wrinkles. The opening scene shows the loose ball beside the open model. Only geometry has been checked. Check the printed 5 × 5 cm square at 100%, then test fold stiffness, string friction, elastic return, grip and child use in person.

The optional 10 × 1 × 0.2 cm stick overlaps the wrist by 2 cm. A centred 1.5 cm tape band clears the nearest hole edge by 0.100 cm on each side. The stick clears the nominal ball by 0.621 cm. The one-finger setup has 0.200 cm minimum horizontal clearance between the modelled guides or folding panels and the table corner in the sampled pose. The two pointing angles (35° and 60°) check clearance and do not predict the response to a 5 mm pull. Measurements do not establish handle adhesion, elastic fibre wear, fingertip visibility, or fit of a family-traced outline.

## 📚 Sources and precautions

- [InformedHealth, How do hands work?](https://www.ncbi.nlm.nih.gov/books/NBK279362/) describes opposing the thumb, muscle action and the paths of flexor and extensor tendons. A relaxed strip on the back assists reopening in this model. Human fingers use muscles and tendons for extension.
- [South Dakota State University Extension’s Robo Hand, p. 4](https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf) uses strings threaded through straw segments to move paper fingers. This design folds a single piece of card, uses separate short guides and routes each string through the palm to enable the thumb comparison.
- [American Association for Pediatric Ophthalmology and Strabismus](https://aapos.org/glossary/eye-injury-and-safety) lists rubber bands among everyday eye hazards. The adult alone pierces the card on a thick board and cuts relaxed bands. Keep faces away and stop for fraying, tearing or loose tape. Lower the palm and ease off tension slowly.
- [Health Canada, Safety tips for specific toy types](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html) covers small parts and cords. Keep scraps, strings and the model away from toddlers. Use loose ends without loops around fingers.

## 🔬 Checked science

- Opposition is the thumb movement that touches the thumb tip to a fingertip, so the thumb can work against the fingers.[^1] The source defines the movement; that it helps hold a ball against the fingers is the standard reading of that movement and is not stated in these words. The model hinges the thumb opposite the fingers, a simplification.
- Flexor tendons connect forearm muscles to the finger bones and bend the fingers, as strings do in the model.[^2] Other tendons straighten the fingers, which the elastic bands imitate on the back of the hand.[^3] Rubber bands only imitate the return; a real hand straightens with muscles.
- The manual illustrates tongs as a third-class lever.[^4] With the fingers between the joint and the tips, the tips travel farther because they are farther from the pivot. Gripping a potato from two sides is the card’s example.
- Rubber bands can cause eye injuries, so the model is kept away from faces.[^5]
- Long strings can wrap around a child's neck and cause strangulation, so strings are never wound around fingers or left near toddlers.[^6] (WebFetch only; curl cannot negotiate the page.)

## 📝 Changelog

- **v2.0** — Add a grip, a traced adult hand and matched tests of corrugation direction and elastic pulls.
- **v1.1** — Replace inaccessible sources for *Mechanical hand* and update the supporting notes.
- **v1.1** — Change the materials to two straws and 100 cm cord, and add checked-science sources.
- **v1.0** — Introduce *Mechanical hand* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 9.5 Types of Body Movements, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements>. "Opposition is the thumb movement that brings the tip of the thumb in contact with the tip of a finger." Fetched 2026-12-15.

[^2]: Flexor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/patients/conditions/26/flexor_tendon_injury>. "The flexor tendons are strong smooth cords that connect the muscles of the forearm to the bones in the fingers and thumb." Fetched 2026-12-15.

[^3]: Extensor tendon injury, The British Society for Surgery of the Hand. <https://www.bssh.ac.uk/_userfiles/pages/files/Patients/Conditions/extensor_tendon_injury_2.pdf>. "The extensor tendons are strong smooth cords that straighten the fingers by connecting the muscles of the forearm and hand to the bones" Fetched 2026-12-15.

[^4]: Fire Fighting Equipment & Hand Tools, San Diego Fire-Rescue Department Drill Manual, Classification of Levers and examples, pp. 5-37–5-38. <https://www.sandiego.gov/sites/default/files/2025-03/fire-rescue-drill-manual-chapter-05.pdf#page=40>. "The force is applied between the load and the fulcrum." Fetched 2026-12-20.

[^5]: Eye Injury and Safety, American Association for Pediatric Ophthalmology and Strabismus. <https://aapos.org/glossary/eye-injury-and-safety>. "Many common household items can injure the eyes. These include bungee cords, forks, coat hangers, rubber bands, gardening tools, and kitchen tools." Fetched 2026-12-20.

[^6]: Safety tips for specific toy types, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html>. "Long cords, strings or ribbons can wrap around a child’s neck and cause strangulation." Fetched 2026-12-15.
