# 🔦 Indoor pinhole camera

Can a spot on a screen move down as a torch moves up? In [Shadow theatre](../shadow-theatre/README.md) the child studies the outline a toy blocks. Here a small opening selects the light that reaches the screen. The child follows the position of a bright source in its image.

## 🧪 Family trial

Use a table in a room that can be darkened. Prepare the cards in good light. Start with an opaque black A4 sheet and a matte white one. An adult makes a single 2 mm opening in the black card on a cutting board and puts the skewer away. Stand both sheets on their long edges with the 4 cm folds pointing away from the torch.

1. Draw a prediction for each height. Align the centres of the three parts. Leave 15 cm horizontally from the lens face to the mask and another 15 cm from the mask to the screen. Measure between the main faces, clear of the folded edges.
2. Keep the same wide beam, brightness, room lighting and viewing position. An adult holds the torch level and raises it beside a vertical ruler. Keep the zero at the table. Check the lens centre at 5, 10 and 15 cm. The opening should stay lit at every height.
3. Sit to the side and look only at the white screen. Sketch where the centre of the spot falls each time. If it disappears, record that. Check the room is dark enough and the beam covers the hole before repeating all three trials. Switch on the room lights before moving around.
4. To measure travel, mark the first and last spot centres on the card and measure between the marks with the room lights on. For the final challenge, predict and check the spot position at a lens height of 12 cm.

Allow about 20 minutes. Estimated additional cost is CZK 0 with leftover card and a skewer, plus an existing or borrowed torch with AA batteries, cutting board, ruler and pencil. No purchases, print tests, physical builds or child trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/pinhole_camera.py) checks the [dimensions](dimensions.yaml) and keeps the 10 cm trial in the scene. Each folded face measured 21.70 cm across, with 4 cm on each side for a total of 29.70 cm. The circular cut measured 2 mm across at 10 cm above the table. Both horizontal gaps measured 15 cm. At each lens height the centre line cleared the opening and hit the white surface. The illustrative full beam angle of 48° covered the opening at all four heights.

| Lens centre above table (cm) | Ideal centre on screen above table (cm) | Lowest torch edge above table (cm) |
| ---------------------------: | --------------------------------------: | ---------------------------------: |
|                            5 |                                      15 |                               3.40 |
|                           10 |                                      10 |                               8.40 |
|                           15 |                                       5 |                              13.40 |
|                           12 |                                       8 |                              10.40 |

These are geometry checks. With equal gaps, the centre line continues the same vertical distance beyond the hole as it travelled to reach it. The [side view](drawings/rays.svg) overlays three separate trials. The render leaves out hands for clarity. Beam shape, glare, room light and the steadiness of the cards and torch need a physical trial.

## 💡 Science and precautions

[University of Colorado Boulder’s pinhole demonstration](https://physicslabs.colorado.edu/demos/optics/geometrical-optics/pinhole/introducing-a-pinhole/) shows inverted images of vertically spaced LEDs. This adaptation moves one LED torch between heights. [University of Iowa’s demonstration](https://instructional-resources.physics.uiowa.edu/6a6121-pinhole-camera-pinhole-images) explains the importance of contrast in a dark room.

Use only the LED torch indoors, never sunlight. Keep the light away from faces. Never look through the hole. Switch off if dazzled or if a card falls. Check that the battery cover is secure. Only the adult uses the pointed skewer.

## 🔬 Checked science

- Light travels in straight lines, so a ray from a high torch slopes down to the hole and keeps going down.[^1]
- A pinhole camera makes a small upside-down image.[^2]
- Each point of light makes its own inverted image point, so a higher torch gives a lower spot.[^3] Simplified: the source shows an array of LEDs, while the card moves a single torch and treats its lens as a point.
- A larger hole gives a brighter but less focused image, which is why the card uses a small 2 mm hole.[^4] Simplified: the source gives the trend only, not the 2 mm figure.
- Never aim the LED torch at anyone’s eyes.[^5]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Indoor pinhole camera* and revise the trial instructions.
- Drop cutting and craft supervision links and keep the practical notes.
- **v1.1** — Replace inaccessible sources for *Indoor pinhole camera* and update the supporting notes.
- **v1.1** — Add checked-science sources on the pinhole image and note the unverified torch-light safety point.
- **v1.0** — Introduce *Indoor pinhole camera* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Light and shadows, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/2771-light-and-shadows>. "light rays travel in a straight line at nearly 300,000 kilometres per second." Fetched 2026-12-15.

[^2]: Pinhole cameras and eyes, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/58-pinhole-cameras-and-eyes>. "describe how a pinhole camera produces a small upside-down image" Fetched 2026-12-15.

[^3]: Introducing a pinhole, Physics Lab demonstrations, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/pinhole/introducing-a-pinhole/>. "each point source creates a distinct inverted image point" Fetched 2026-12-15.

[^4]: Pinhole cameras and eyes, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/58-pinhole-cameras-and-eyes>. "explain why a larger hole produces a brighter but less focused image" Fetched 2026-12-15.

[^5]: Light, lighting and screens, Swiss Federal Office of Public Health. <https://www.bag.admin.ch/en/light-lighting-and-screens>. "Never aim the beam of an LED flashlight at the eyes of another person or animal." Fetched 2026-12-15.
