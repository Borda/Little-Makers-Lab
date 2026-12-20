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

[The University of Waikato’s Science Learning Hub](https://www.sciencelearn.org.nz/resources/2771-light-and-shadows) explains how an opaque object blocks light and forms a shadow. This activity uses a seated toy and a translucent screen. The angle changes which parts block the same paths through the beam.

Never look into the light or aim it at eyes. An adult checks that the battery cover is secure and switches off the torch if the screen falls or anyone is dazzled.

## 🔬 Checked science

- An opaque object stops light, so a shadow forms behind it.[^1] The bear is the opaque object.
- Light travels in straight lines, so the shadow follows the outline the bear presents to the torch.[^2]
- The shape of the object decides the shape of its shadow, so turning the bear changes the ears you see.[^3]
- A point-like light gives a sharp shadow.[^4] Simplified: the torch is a wide beam, not a point, so real shadow edges are softer than the card model.
- Never aim the LED torch at anyone’s eyes.[^5]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Shadow theatre* and revise the trial instructions.

- **v1.2** — Show the audience on the opposite side of the screen from the torch.

- **v1.1** — Refresh the sources and supporting notes for *Shadow theatre*.

- **v1.1** — Add checked-science sources behind each shadow claim.

- **v1.0** — Introduce *Shadow theatre* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "If the object they hit is opaque, the light cannot pass through, and a shadow forms." Fetched 2026-12-15.

[^2]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "light rays travel in a straight line at nearly 300,000 kilometres per second." Fetched 2026-12-15.

[^3]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "The shape of the object determines the shape of the shadow." Fetched 2026-12-15.

[^4]: Shadows, Physics Undergraduate Labs, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/straight-line-propagation/shadows/>. "A point source (Mini Maglite) casts sharp shadows" Fetched 2026-12-15.

[^5]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.
