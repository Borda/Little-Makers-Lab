# 🧽 Quieting vibrations

Can you feel a tap in the tabletop when a sponge separates the box from the wood? This card explores vibration travelling from one object to another. The [bell](../damped-bell/README.md) explores how long the source rings and the [ruler](../vibrating-ruler/README.md) explores pitch.

## 🧪 Family trial

Allow an estimated 15 minutes for ages 7–12 with an adult. Use an empty lidded cardboard box, a clean dry sponge or soft foam, a ruler and a pencil at a sturdy indoor wooden table. Estimated additional cost is CZK 0 with household supplies. No purchase has been recorded.

1. Mark the centre of the lid. Predict which tap will feel weaker at the table. Rest one fingertip lightly on the bare wood 3 cm from the middle of a short side of the box. Remove the ruler.
2. Tap the cross gently with a finger of the other hand. Keep the sensing finger still. Have the adult lift the box, centre the sponge underneath and return the box to the same spot. Keep the sponge clear of the finger. Once the adult lets go, repeat the same gentle tap.
3. Score what the resting finger felt each time. Use 0 for no sensation, 1 for weak and 2 for strong. Repeat the pair twice, removing the sponge between pairs. Count how often the second score was lower. Ties and zeros are valid. Stop if the box slips or the taps get loud.
4. Predict what will happen with the sensing finger 6 cm away and repeat the comparison, changing only that distance.

Hand taps vary in strength. A score describes one person's impression and cannot measure vibration amplitude or sound level. The family trial still needs to check whether the taps are detectable, whether the child can keep the finger still and how long the activity takes.

## 📐 Geometry

The [Blender model](scripts/vibration_isolation.py) checks the [example dimensions](dimensions.yaml) against the finished meshes. The 8 × 5 cm box stands directly on the tabletop or on a centred 10 × 7 cm sponge with 1 cm of pad beyond each side. The base and lid top measured 0 and 2.5 cm above the table in the first position, then 2 and 4.5 cm in the second. Both positions passed contact and alignment checks. At the two test distances the fingertip point clears the sponge by 2 and 5 cm. The opening shows the padded trial. The scene leaves sponge compression and vibration unmodelled.

## 📚 Sources

- [NIOSH on machine vibration isolation](https://www.cdc.gov/niosh/noise/prevent/engineering.html) explains how a mounting can reduce vibration transmitted to a floor and why the effect depends on the support. The box, sponge and touch scale are a household adaptation.
- [WHO safe listening advice](https://www.who.int/news-room/questions-and-answers/item/deafness-and-hearing-loss-safe-listening) informs the low sound level and stopping rule. Keep taps gentle even if the child feels nothing.

## 🔬 Checked science

- Sound travels through solids.[^1] The wooden table is the solid in this test. Whether the child can feel the tap is an observation to record.
- A machine placed on vibration isolators passes less vibration into the floor.[^2] The page was read through a fetch tool only, because the site refuses plain downloads (WebFetch only). It names no sponge or foam, so a kitchen sponge is a household model of an isolator.
- A soft pad can use up vibration because a damping force removes energy from a vibrating system.[^3] The source treats a mass on a spring, so "the sponge squashes and uses up part of it" is a simplified picture.
- The earlier card line "a washing machine stands on rubber feet" was not found in any source and is replaced by the isolator example above. unable to verify the washing machine example.

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Quieting vibrations* and revise the trial instructions.
- **v1.1** — Cite Baylor College of Medicine for sound transmission through solids.
- **v1.1** — Add checked-science sources and replace the washing-machine example with a sponge isolator.
- **v1.0** — Reuse shared 3D helpers for mesh measurements after modifiers.
- **v1.0** — Introduce *Quieting vibrations* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Sound, Baylor College of Medicine. <https://www.bcm.edu/healthcare/specialties/ear-nose-and-throat/for-patients/how-ear-works/sound>. "Sound waves travel fastest in solids, slower in liquids and slowest in air." Fetched 2026-12-15.

[^2]: Noise: engineering controls, NIOSH (US CDC). <https://www.cdc.gov/niosh/noise/prevent/engineering.html>. "This prevents vibrations from travelling through the floor and generating noise where the worker is located." Fetched 2026-12-15 (WebFetch only).

[^3]: University Physics Volume 1, section 15.5 Damped Oscillations, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations>. "the non-conservative damping force removes energy from the system, usually in the form of thermal energy". Fetched 2026-12-15.
