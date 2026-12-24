# 🧽 Quieting vibrations

Can you feel a tap in the tabletop when a sponge separates the box from the wood? This card explores vibration travelling from one object to another. The [bell](../damped-bell/README.md) explores how long the source rings and the [ruler](../vibrating-ruler/README.md) explores pitch.

## 🧪 Family trial

Allow an estimated 15 minutes for ages 7–12. The child does every step alone. An adult only checks the table and stops the test if needed. Use an empty lidded cardboard box of about 8 × 5 cm, a clean dry sponge of about 10 × 7 cm or soft foam, a ruler and a pencil at a sturdy indoor wooden table. Estimated additional cost is CZK 0 with household supplies. No purchase has been recorded.

1. Close the box and mark the middle of the lid. Predict what the finger will feel once the box stands on the sponge.
2. Set the ruler against the short side and rest one fingertip on the bare wood at 3 cm. Remove the ruler. Tap the cross gently once with the other hand and score the signal as 0 for none, 1 for weak or 2 for strong. If nothing is felt, tap a little harder and keep that strength. If there is still nothing, record 0.
3. Keep the sensing finger still. With the free hand move the box aside, put the sponge in its place about 2 cm from the finger and stand the box in the middle of the sponge. Repeat the same gentle tap and score it.
4. Try two more pairs. Start the second pair with the sponge, so that tired or practised taps do not always favour the same setup. Count how often the signal was weaker on the sponge. Ties and zeros are valid. Stop if the box slips or the taps get loud.

The younger challenge swaps the sponge for a folded sock. The older one repeats both taps with the finger 6 cm from the box. As an easier start, a younger child closes their eyes and raises a hand at each felt tap while a friend taps. The last sentence of the explanation invites the child to compare a buzzing phone on the table and on the sponge. Its result has not been tried. The [quiet box](../quiet-box/README.md) comes next.

Hand taps vary in strength. A score describes one person's impression and cannot measure vibration amplitude or sound level. The family trial still needs to check whether the taps are detectable, whether the child can change the sponge with one hand and keep the finger still and how long the activity takes.

## 📐 Geometry

The [Blender model](scripts/vibration_isolation.py) checks the [example dimensions](dimensions.yaml) against the finished meshes. The 8 × 5 cm box stands directly on the tabletop or on a centred 10 × 7 cm sponge with 1 cm of pad beyond each side. The base and lid top measured 0 and 2.5 cm above the table in the first position, then 2 and 4.5 cm in the second. Both positions passed contact and alignment checks. At the two test distances the fingertip point clears the sponge by 2 and 5 cm. The opening shows the padded trial on a light wooden table. The scene leaves sponge compression and vibration unmodelled.

## 📚 Sources

- [NIOSH on machine vibration isolation](https://www.cdc.gov/niosh/noise/prevent/engineering.html) explains how a mounting can reduce vibration transmitted to a floor and why the effect depends on the support. The box, sponge and touch scale are a household adaptation.
- [WHO safe listening advice](https://www.who.int/news-room/questions-and-answers/item/deafness-and-hearing-loss-safe-listening) informs the low sound level and stopping rule. Keep taps gentle even if the child feels nothing.

## 🔬 Checked science

- Sound travels through solids.[^1] The wooden table is the solid in this test. Whether the child can feel the tap is an observation to record.
- A machine placed on vibration isolators passes less vibration into the floor.[^2] The page was read through a fetch tool only, because the site refuses plain downloads (WebFetch only). It names no sponge or foam, so a kitchen sponge is a household model of an isolator.
- A soft pad can use up vibration because a damping force removes energy from a vibrating system.[^3] The source treats a mass on a spring, so "the sponge squashes and uses up part of it" is a simplified picture.
- The earlier card line "a washing machine stands on rubber feet" was not found in any source and was removed. unable to verify the washing machine example. The card now ends with the phone test, which makes no claim about its result.

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Sound-muffling box*. Redraw the illustrations in the shared style. Rearrange the picture guide into 3 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation.
- **v2.0** — Add family play and discovery tasks to *Quieting vibrations* and revise the trial instructions.
- **v1.1** — Cite Baylor College of Medicine for sound transmission through solids.
- **v1.1** — Add checked-science sources and replace the washing-machine example with a sponge isolator.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Quieting vibrations* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound, Baylor College of Medicine. <https://www.bcm.edu/healthcare/specialties/ear-nose-and-throat/for-patients/how-ear-works/sound>. "Sound waves travel fastest in solids, slower in liquids and slowest in air." Fetched 2026-12-15.

[^2]: Noise: engineering controls, NIOSH (US CDC). <https://www.cdc.gov/niosh/noise/prevent/engineering.html>. "This prevents vibrations from travelling through the floor and generating noise where the worker is located." Fetched 2026-12-15 (WebFetch only).

[^3]: University Physics Volume 1, section 15.5 Damped Oscillations, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations>. "the non-conservative damping force removes energy from the system, usually in the form of thermal energy". Fetched 2026-12-15.
