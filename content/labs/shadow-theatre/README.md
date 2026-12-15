# 🔦 Shadow theatre

## 🧸 Family trial

Can a viewer recognise a seated animal from its shadow? Keep the card and the toy out of the viewer’s sight. Fold the short ends of a landscape A4 sheet towards the audience to make two 4 cm feet. Use a level indoor table in a dim room. An adult points a wide-beam AA torch at the screen with its lens 30 cm away. Keep the beam, screen and room lighting fixed. Centre the seat of a 10 cm toy with distinct ears 8 cm behind the paper.

Turn only the toy. Start facing the paper, turn halfway towards a side view and finish in profile. Predict and count distinct ear shapes in each shadow. Count two ears that merge into a single bump as one visible shape. Ask the viewer to name the animal after all three views. This is a game for one viewer, so a later guess can draw on earlier clues. The ear count gives a separate observation to compare.

Allow about 20 minutes. Estimated additional cost is CZK 0 with a spare sheet and an existing or borrowed toy, torch with batteries, ruler and pencil. No purchase or family trial has been recorded.

## 📐 Geometry

The [model](scripts/shadow_theatre.py) uses the [dimensions](dimensions.yaml) to check a 29.7 × 21 cm sheet with a 21.7 cm central panel. The lens and toy centre are 30 cm and 8 cm from the panel. The assembled bear rests on the table and clears the paper and torch in every pose. The studio shows the toy from backstage, with the bear turned sideways.

| Pose               | Upper shadow edge above table (cm) | Nearest side margin (cm) |
| ------------------ | ---------------------------------: | -----------------------: |
| Facing the screen  |                              13.02 |                     6.29 |
| Halfway            |                              13.93 |                     5.69 |
| Sideways           |                              14.38 |                     5.36 |
| Back to the screen |                              13.02 |                     6.17 |

These fit checks project mesh vertices from an ideal point just in front of the lens. The table intercepts the bottom of the shadow at the feet. Check screen stability, paper translucency, beam coverage, visible ears and audience guesses with real materials. The illustration cannot establish those outcomes.

## 💡 Sources and precautions

[Science Buddies’ shadow play](https://www.sciencebuddies.org/teacher-resources/lesson-plans/shadow-play) explains how an opaque object interrupts light on its way to a translucent screen. This activity replaces the cut-out puppets with a seated toy. The angle changes which parts block the same paths through the beam.

Follow the [Smithsonian Hirshhorn Museum’s torch safety advice](https://hirshhorn.si.edu/explore/mini-art-lesson-illumination-station/). Never look into the light or aim it at eyes. An adult checks that the battery cover is secure and switches off the torch if the screen falls or anyone is dazzled.

## 🔬 Checked science

- An opaque object stops light, so a shadow forms behind it.[^1] The bear is the opaque object.
- Light travels in straight lines, so the shadow follows the outline the bear presents to the torch.[^2]
- The shape of the object decides the shape of its shadow, so turning the bear changes the ears you see.[^3]
- A point-like light gives a sharp shadow.[^4] Simplified: the torch is a wide beam, not a point, so real shadow edges are softer than the card model.
- Never aim the torch at anyone’s eyes: unable to verify with a source opened in this session.

## 📝 Changelog

- **v1.1** — Add checked-science sources behind each shadow claim.
- **v1.0** — Introduce *Shadow theatre* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "If the object they hit is opaque, the light cannot pass through, and a shadow forms." Fetched 2026-12-15.

[^2]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "light rays travel in a straight line at nearly 300,000 kilometres per second." Fetched 2026-12-15.

[^3]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "The shape of the object determines the shape of the shadow." Fetched 2026-12-15.

[^4]: Law of Geometric Propagation, Geometric Optics lecture notes, University of Texas at Austin. <https://farside.ph.utexas.edu/teaching/316/lectures/node126.html>. "an opaque object illuminated by a point source of light casts a sharp shadow whose dimensions can be calculated using geometry." Fetched 2026-12-15.
