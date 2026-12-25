# 🖐️ Mechanical hand

Can an opposing thumb change how often four folding fingers lift a paper ball? The separate string-finger activity asks which joint bends first. Here the child operates a whole grip with both hands and counts successful lifts with the same four fingers in both conditions.

## 🧪 Family trial

Use a clear indoor table. The child works alone during the test: one hand holds the forearm of the model, the other pulls the tabs. Hold the model straw side down just above the centre of one soft 6 cm paper ball. In A pull only the tab that joins the four finger strings, to first light resistance, and leave the thumb straight. In B pull both tabs together. Raise both hands 2 cm. Count a success if the ball stays clear of the table for a count of two. Write a guess first, then alternate A and B until each has three tries, restoring the shape and place of the same sheet before each one. Pull force, ball deformation and practice remain possible sources of variation.

The fingers differ in length, so the free ends of equal strings no longer line up. The child joins the four strings with tape while the fingers lie flat and every string is just tight. From then on one tab moves all four strings by the same length, in A and in B alike. The tab also gives the pulling hand something flat to hold, so no string has to pass round a finger.

Allow 75–125 minutes for ages 10–12. The glue needs 10 minutes under a book, and the child cuts the straws and strings meanwhile. The adult cuts the bands beforehand and pierces the five holes, two of them through the brace as well. The time is an estimate, not a timed build. Estimate CZK 20–60 for the amounts used with a reused parcel box, paper, string, straw, tape and bands. Borrow household scissors, a ruler, pencil, glue stick, book, awl and cutting board. These are planning estimates. No purchase prices or lift counts from the family have been recorded.

A family without a printer traces an adult hand and takes the sizes from the tip on the first construction page. Adult fingers are longer than the modelled ones and would reach the table before they close, so the tip shortens them to 6 cm. A traced outline has not been modelled. The `easier` line keeps a simple version: the hand alone, without the brace and strings, folded by hand.

## 🏗️ Construction

- **Outline.** Four fingers of different length share one straight fold line, so a child sets the ruler once. The palm narrows into a forearm that serves as the handle.
- **Ribs.** In the hand the ribs run across the fingers, parallel to the finger folds, so a pressed line follows a rib. The thumb folds cross the ribs at 35° and need a firmer press.
- **Brace.** One straight strip, 2.6 × 15 cm, stiffens the back of the forearm and palm. It needs four straight cuts and no tracing. Its ribs run along the forearm and cross those of the hand. It lies flush with the straight edge of the forearm opposite the thumb, 1 cm from the end, stays behind the outline and stops short of the finger folds. Glue holds its face. Two tapes round the forearm and one across the top end hold its edges.
- **Thumb.** A thumb hinged across its own length at the side of the palm would push sideways, at right angles to the fingers. Its fold therefore slants like the crease around the ball of a real thumb, so the thumb turns towards the fingers as it rises.

These are design reasons. Folding force, stiffness and wear have not been measured.

## 🔁 Family variants

The family reported tracing an adult hand on corrugated board, pulling with elastic and adding a handle, and the hand worked. That build is the reason for the present outline, material and forearm. It does not prove the printed sizes, the slanted thumb fold, the brace or the tabs. The `prototype` stamp belonged to the earlier build and has been withdrawn until a family builds this one.

The family pulled the fingers with elastic instead of string, chosen to imitate springy tendons. The materials therefore offer thin elastic as an alternative. Elastic stretches before the finger bends, so use one kind for all five fingers and for the whole series. A test finger with ribs along its length is the idea under 🚀 Improve.

## 📐 Geometry

Run `make model mechanical-hand`. The [measurements](dimensions.yaml) drive the [print pattern and the opening](scripts/hand_parts.py). That script also hands the outlines to the [scene](scripts/mechanical_hand.py), so the sheet and the model share every line. The drawings of the steps are fixed files in `drawings/` at the same proportions.

The outline measures 139.6 × 234.5 mm on the sheet. The fingers are 1.6 cm wide at the fold on a 2.1 cm pitch and 5–6.4 cm long. The thumb has two segments of 2.7 cm measured across its folds. Each digit carries three 1 cm straw guides. A 0.1 cm string fits a 0.4 cm bore and a 0.3 cm hole. The forearm is 3.8 cm wide, 9 cm long and 0.6 cm thick where the brace backs it. The holes lie 2.6 cm from the finger fold and 3 cm from the thumb fold.

The card and straw meshes were checked against a nominal 6 cm sphere centred 3.45 cm from the palm plane, 3.5 cm from both fold lines. The table is tangent to the far side of the sphere. The bent segments stand at 81° and 111° from the palm plane.

| Pose                       | Smallest gap between digits (cm) | Minimum ball clearance (cm) | Minimum table clearance (cm) |
| -------------------------- | -------------------------------: | --------------------------: | ---------------------------: |
| A · Fingers bent           |                            0.500 |                       0.218 |                        0.194 |
| B · Fingers and thumb bent |                            0.500 |                       0.025 |                        0.194 |

In B the flat pad of the thumb faces the centre of the ball, 0.381 cm away, and lies 145.1° round the ball from the middle and ring fingers. A straight line between opposed pads would give 180°. To hold the ball at 145.1° with two pads, the friction coefficient has to reach about 0.31. The model rejects a thumb that meets the ball with its edge or comes from less than 140°.

On the flat hand the straws clear the folds by 0.383 cm, the knot tape clears the straw by 0.050 cm and the band tape clears folds and holes by 0.150 cm. Each hole passes through the brace or beside it, at least 0.254 cm from its edge, and no band tape lies over that edge. At least 2.188 cm of string remains beyond a tab 8 cm above the palm.

These are approach poses before squeezing, with ideal hinges on the printed face. Real corrugated card crushes at the fold. The clearances exclude tape, strings, elastic and paper wrinkles. Only geometry has been checked. Check the printed 5 × 5 cm square at 100%, then test cutting between the fingers, fold stiffness, string friction through the brace, elastic return, grip and child use in person.

## 📚 Sources and precautions

- [InformedHealth, How do hands work?](https://www.ncbi.nlm.nih.gov/books/NBK279362/) describes opposing the thumb, muscle action and the paths of flexor and extensor tendons. A relaxed strip on the back assists reopening in this model. Human fingers use muscles and tendons for extension.
- [South Dakota State University Extension’s Robo Hand, p. 4](https://extension.sdstate.edu/sites/default/files/2021-09/S-0016-10.pdf) uses strings threaded through straw segments to move paper fingers. This design folds the digits of one outline, uses separate short guides and routes each string through the palm to enable the thumb comparison.
- [American Association for Pediatric Ophthalmology and Strabismus](https://aapos.org/glossary/eye-injury-and-safety) lists rubber bands among everyday eye hazards. The adult alone pierces the cardboard on a thick board and cuts relaxed bands. Keep faces away and stop for fraying, tearing or loose tape. Put the hand down and ease off tension slowly.
- [Health Canada, Safety tips for specific toy types](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html) covers small parts and cords. Keep scraps, strings and the model away from toddlers. Use loose ends without loops around fingers.

## 🔬 Checked science

- Opposition is the thumb movement that touches the thumb tip to a fingertip, so the thumb can work against the fingers.[^1] The source defines the movement; that it helps hold a ball against the fingers is the standard reading of that movement and is not stated in these words. The model turns the thumb towards the fingers on one slanted fold, a simplification.
- Flexor tendons connect forearm muscles to the finger bones and bend the fingers, as strings do in the model.[^2] Other tendons straighten the fingers, which the elastic bands imitate on the back of the hand.[^3] Rubber bands only imitate the return; a real hand straightens with muscles.
- The manual illustrates tongs as a third-class lever.[^4] With the fingers between the joint and the tips, the tips travel farther because they are farther from the pivot. Gripping a potato from two sides is the card’s example.
- Rubber bands can cause eye injuries, so the model is kept away from faces.[^5]
- Long strings can wrap around a child's neck and cause strangulation, so strings are never wound around fingers or left near toddlers.[^6] (WebFetch only; curl cannot negotiate the page.)

## 📝 Changelog

- **v4.0** — Replace the thin card and lolly stick with a hand outline in corrugated card, a glued and taped brace behind the palm and forearm, a slanted thumb fold and two pull tabs. Set the time to 75–125 minutes. Withdraw the prototype stamp until the new build is tried.
- **v3.0** — Add a simpler start and a link to *Reaching grabber*. Set the time to 90 minutes instead of 60–90. Redraw the illustrations in the shared style. Revise the steps, supplies and adult guidance. Update the model dimensions. Record a family build and offer thin elastic in place of the string.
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
