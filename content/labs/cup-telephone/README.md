# ☎️ Cup telephone

## 🧪 Family trial

One child listens and a partner whispers. The partner says three new secret words with the string tight, three with the string sagging and three with the string tight again. The listener repeats them and writes how many were right, so each string position gives a count from 0 to 3. Use words of similar length and the same quiet whisper throughout. One step closer is enough to make the string sag. That step also shortens the air path slightly, so faint direct speech can still be heard in either condition. The listener covers the other ear.

The child marks the bases, threads the string, ties both clips and seats them. The adult only pierces the two holes, about 3 mm wide (2.8 mm in the model). The construction pages finish one cup completely before the second, because the first clip then holds the string while the child ties the second one. Two checks show a string that touches a chair and a clip that has come loose. The first challenge asks the partner to pinch the tight string while whispering. The second builds the can telephone. The lab leads to [the spider web](../web-threads/README.md), where a taut thread carries a tug.

Use clean paper cups, a cotton cord and a pair of paper clips. With reused cups and supplies on hand, the consumed materials are estimated at CZK 5–20 and the pencils are reusable. Measure speech clarity with a physical build.

## 🔎 Sources and safety

The paper-clip anchors and taut-versus-slack comparison come from the [Scientific American string telephone activity](https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home/). The cord carries vibrations between the cup bottoms. An adult makes the holes, supervises the trial outside walking routes and puts the long cord away immediately afterward. Health Canada describes the entanglement risk from [long cords and strings](https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html). Keep the small clips away from children under three. [CPSC small-parts guidance](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).

## 📐 Model

The [geometry](dimensions.yaml) represents a pair of matching cups and a 298 cm free span from an approximately 3 m cord. The opening shows the cord in loose coils on a tabletop, and each cup rests on its base edge and its rim. The trial drawing shows the same cord stretched straight and allowed to sag. Blender measured a 298 cm free span across both taut trials. The sagging check used the same cord across a 285 cm span with a 38.0 cm drop. The 2.8 mm holes admit the 1.6 mm cord and the clips fit flat behind the bases.

## 🥫 Can telephone

The optional [can telephone sheet](drawings/craft.svg) adds a sturdier pair made from two clean food cans and compares it with the cup telephone. The cup route stays complete. The last challenge asks the child to build it with an adult and guess which telephone sounds louder. The card footer links to the sheet.

- Picture 1 shows the loose parts: two cans, tape, two paper clips and a new 3 m cotton string. A separate box beside the adult symbol holds the adult's tools: a hammer, a 3 mm nail, a clothes peg and a wooden board.
- Picture 2: an adult checks that each rim is smooth and folds short pieces of tape over it all round. The enlargement shows the tape covering both sides of the cut edge. The model assumes 19 mm tape. A 7.3 cm can takes seven 4 cm strips that overlap round the rim.
- Picture 3: an adult stands each can upside down on its taped rim on the board and taps the nail through the centre of the base. The clothes peg grips the nail, so the fingers stay away from the nail and the hammer. The torn edge of the hole faces into the can. The adult then tapes over it inside and pierces the tape again from outside.
- Picture 4: the child feeds the string through the hole and out of the open mouth, ties the clip outside the can and pulls it in. The child never reaches inside. The view into the can shows the clip lying flat across the hole on the inside tape.
- Picture 5 is the record grid. The same two people say the same words just as quietly into each telephone, with the string tight, pinched by a hand and loose. The child marks the louder telephone in each column.

Model results from `make model cup-telephone`. The script builds both can sizes beside the cups and hides them from renders, so the opening image is unchanged. Can sizes are design assumptions for a small and a common food can, not measured local cans.

| Check                                      | 6.5 cm can | 7.3 cm can |
| ------------------------------------------ | ---------- | ---------- |
| Free cord between the bases (cm)           | 298        | 298        |
| Nail hole for the 1.6 mm cord (mm)         | 3.0        | 3.0        |
| Clip clearance inside the flat base (cm)   | 1.59       | 1.99       |
| Rim tape on each side of the cut edge (cm) | 0.94       | 0.94       |
| 4 cm tape pieces round the rim (count)     | 6          | 7          |
| Nail left above the base seam (cm)         | 4.6        | 4.6        |

- The free cord matches the cup telephone exactly, so string length is not a difference between the two telephones.
- The clip wires lie 0.345 cm from the hole centre, outside the 0.23 cm burr, so each clip lies flat across the hole.
- The upturned can stands on its taped rim on the board, and the nail head stays clear of the base seam for the hammer.

This is a geometry check. Which telephone sounds louder, whether a base dents before the nail goes through and how well the tape holds still need a physical build and a child trial. The torn edge of each nail hole faces into the can. The card adds inside tape and tells the child never to reach in. Whether that keeps fingers off the edge is unchecked. The model predicts no winner. Estimated cost is reused cans, a second 3 m of cotton string and two clips, within about CZK 50. No prices have been checked. The card lists only the cup supplies, and the sheet shows the can parts and tools.

## 🔬 Checked science

- Your voice shakes the air in the cup, which shakes the cup base.[^1]
- The shaking runs along the string into the other cup base, which shakes the air in that cup, and a slack string loses it.[^2][^3] The source tests a tight string against a slack one with the same cups, as the card does.
- Long cords can wrap around a child's neck.[^4] The card keeps the cord away from necks and puts it away after the trial.
- Small parts such as the paper clips are a choking risk for children under three.[^5] The CPSC page states the rule for toys and children's products, so the card applies it to the clips by analogy.
- The tabletop also carries a sound to an ear laid on it.[^6] The card only asks the child to try a gentle scratch and listen.

## 📝 Changelog

- **v4.0** — Replace sources that the link check cannot open and check the supporting notes.
- **v4.0** — Add a simpler start and a link to *Spider’s web*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the question, steps, adult guidance and explanation.
- **v3.0** — Add family play and discovery tasks to *Cup telephone* and revise the trial instructions.
- **v2.1** — Show the thread passing through the cup bases in section and clarify assembly and listening positions.
- **v2.0** — Add an optional household-parts build, *Tin-can telephone*, with numbered pictures, adult marks and a print-size check, and update the adult help, adapt the challenges to the new build, reword the explanation.
- **v1.2** — Rewrite the test steps and safety wording, and add checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Cup telephone* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Talk through a String Telephone (Bring Science Home: Activity 5), Scientific American. <https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home/>. "your voice vibrated the air inside of the cup, which in turn made the bottom of the cup vibrate". Fetched 2026-12-15.

[^2]: Talk through a String Telephone (Bring Science Home: Activity 5), Scientific American. <https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home/>. "These vibrations were transferred to the string and then into the bottom of your partner's cup". Fetched 2026-12-15.

[^3]: Talk through a String Telephone (Bring Science Home: Activity 5), Scientific American. <https://www.scientificamerican.com/article/talk-through-a-string-telephone-bring-science-home/>. "When the string goes slack, the vibrations dissipate more easily and get lost along the way." Fetched 2026-12-15.

[^4]: Safety advice for specific toy types, Health Canada. <https://www.canada.ca/en/health-canada/services/toy-safety/safety-advice-specific-toy-types.html>. "Long cords, strings or ribbons can wrap around a child’s neck and cause strangulation." Fetched 2026-12-15 (WebFetch only).

[^5]: Small Parts and Choking Hazard Labeling FAQs, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs>. "prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects". Fetched 2026-12-15 (WebFetch only).

[^6]: Hanging Around with Sound: Make Your Own Secret Bell, Scientific American. <https://www.scientificamerican.com/article/hanging-around-with-sound-make-your-own-secret-bell/>. "The sound should be much louder, because the counter is better than air at transmitting the sound vibrations caused by the tapping!" Fetched 2026-12-24.
