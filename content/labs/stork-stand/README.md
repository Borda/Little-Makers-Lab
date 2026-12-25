# 🦩 Stand like a stork

What does the body do when it has to stand on one leg without looking? [Mirror Hands](../mirrored-hands/README.md) tests where the hands are without sight. Here the child feels the balance of the whole body and sees when the foot has to come down.

## 🔍 Trial design

The child stands barefoot on a carpet, side to a clear wall, touches the wall with a finger, lifts one foot, lets go and counts to ten. The same leg then stands with closed eyes. The child draws one dot by the eyes that made the body sway more and repeats both stands. Choosing the leg is the child's own choice, and the same leg in both stands keeps the test fair. The dot gives an order, not a measurement of sway. The child also notices whether the foot came down before ten.

The support is a plain wall, because a chair can tip and has hard edges. One finger touches the wall before each stand and then lets go. The adult kneels at the open side within arm's reach. The child opens the eyes and puts the foot down at a big wobble. No blindfold is used, so the child can look at once. The time challenges stop at 30 seconds. The pillow of the 10–12 challenge lies on the carpet beside the same wall.

Design assumption, unable to verify here: a child of 4 may hold the stand for only a few seconds even with open eyes. The easier start keeps the toes of the other foot on the floor. Some older children may stand still to ten both times. The time challenge then shows more. No family has tried the activity yet. A trial must confirm that children aged 4–6 notice the difference at the first or second try.

Estimated consumables CZK 0. The guess takes about 1 minute, four stands with rests about 5 and the dots 1.

## 📐 Geometry

Run `make model stork-stand` from the repository root. The model poses a child 115 cm tall with one foot on the floor and the fingertip on a wall 45 cm away. It checks that the lifted foot is clear of the floor, that the body stands above the foot, that a carpet of 170 × 110 cm reaches at least 40 cm past the foot on every side and that the kneeling adult is within reach without touching the child. The model says nothing about sway.

## 🔬 Checked science

- The eyes, the ears and sensors in the legs all send signals that the sense of balance needs.[^1] Closing the eyes takes away one of these reports. The picture shows three reports and then two. It is a simplified model, because the brain combines the reports and does not count them.
- The inner ear senses the position of the head.[^2]
- The brain stem uses the reports of the inner ear to adjust posture and balance.[^3] A neighbouring pathway from the brain stem acts on the muscles that hold the posture.[^4] The card says in simple words that the muscles straighten the child.
- Standing on one foot with closed eyes can bring more wobble, and open eyes make it easier again.[^5]
- A completely dark room has the same effect as closed eyes.[^6] A handrail then gives support. NIDCD advises adding handrails for people with a balance disorder.[^7]

## 📝 Changelog

- **v1.1** — Correct the English wording of the challenges and step 1. Redraw the walkthrough.
- **v1.0** — Introduce *Stand like a stork* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Balance Disorders, National Institute on Deafness and Other Communication Disorders. <https://www.nidcd.nih.gov/health/balance-disorders>. "signals to your brain from several organs and structures in your body, specifically your eyes, ears, and the muscles and touch sensors in your legs" Fetched 2026-12-24.

[^2]: Balance Disorders, National Institute on Deafness and Other Communication Disorders. <https://www.nidcd.nih.gov/health/balance-disorders>. "These organs tell your brain the position of your head with respect to gravity" Fetched 2026-12-24.

[^3]: 14.3 Motor Responses, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-3-motor-responses>. "This allows posture, movement, and balance to be modulated on the basis of equilibrium information provided by the vestibular system." Fetched 2026-12-24.

[^4]: 14.3 Motor Responses, on the reticulospinal tract, Anatomy and Physiology 2e, OpenStax. <https://openstax.org/books/anatomy-and-physiology-2e/pages/14-3-motor-responses>. "This tract influences trunk and proximal limb muscles related to posture and locomotion." Fetched 2026-12-24.

[^5]: Standing on One Foot, A Moment of Science, Indiana Public Media, Indiana University. <https://indianapublicmedia.org/amomentofscience/standing-on-one-foot/>. "With eyes closed you may begin to wobble and tilt, but as soon as you open them, things get easier again." Fetched 2026-12-24.

[^6]: Standing on One Foot, A Moment of Science, Indiana Public Media, Indiana University. <https://indianapublicmedia.org/amomentofscience/standing-on-one-foot/>. "You can achieve this same effect by standing on one foot in a completely darkened room." Fetched 2026-12-24.

[^7]: Balance Disorders, National Institute on Deafness and Other Communication Disorders. <https://www.nidcd.nih.gov/health/balance-disorders>. "modify conditions at your home and workplace, such as adding handrails" Fetched 2026-12-24.
