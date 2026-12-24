# 🔦 Indoor pinhole camera

Can a spot on a screen move down as a torch moves up? In [Shadow theatre](../shadow-theatre/README.md) the child studies the outline a toy blocks. Here a small opening selects the light that reaches the screen. The child follows the position of a bright source in its image.

## 🧪 Family trial

Use a table in a room that can be darkened. Prepare the cards in good light. Start with an opaque black A4 sheet and a matte white one. The child marks a dot 15 cm from the corner and 10 cm above the long edge. An adult makes a single 2 mm opening there with a skewer on a wooden board and puts the skewer away. This is the only adult job. The child folds 4 cm at each short side and stands both sheets on their long edges with the folds pointing away from the torch.

1. Lay the torch on a stack of books with its glass sticking out over the edge. Leave 15 cm from the glass to the mask and another 15 cm from the mask to the screen. Measure between the main faces, clear of the folded edges.
2. Add or remove books until the middle of the glass is about 10 cm above the table. Keep one hand on the torch so it does not roll. Sit to the side, darken the room and look only at the white screen. Mark the middle of the spot with the other hand. Switch off, measure the mark up from the table and record it.
3. Switch off. Draw a cross where you expect the next spot. Repeat at 15 cm and 5 cm. Keep the distances, the torch and the room lighting the same.
4. If the beam misses the hole, tilt the torch towards it and keep the middle of the glass at the same height. The straight path from the glass through the hole stays the same. If a card falls, switch off, fold the sides further and measure the gap again.
5. To measure travel, compare the marks with the room lights on. For the last challenge the child chooses a height between 5 and 15 cm and measures how far the guess was from the spot. A younger child moves the torch by hand and points to the spot.

The first height puts the torch level with the hole, so the first spot gives a reference without revealing the direction of travel. The spot is an image of the glowing torch face and can be about as wide as the head, so the child marks its middle.

Allow about 20 minutes. Estimated additional cost is CZK 0 with leftover card and a skewer, plus an existing or borrowed torch, books, wooden board, ruler and pencil. No purchases, print tests, physical builds or child trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/pinhole_camera.py) checks the [dimensions](dimensions.yaml) and keeps the 10 cm trial in the scene. Each folded face measured 21.70 cm across, with 4 cm on each side for a total of 29.70 cm. The circular cut measured 2 mm across at 10 cm above the table. Both horizontal gaps measured 15 cm. At each lens height the centre line cleared the opening and hit the white surface. The illustrative full beam angle of 48° covered the opening at all four heights.

The example torch has a 6 cm head and a 2.8 cm handle. Two, four and six example books bring the middle of the glass to 5, 10 and 15 cm. The handle rested at 8.60 cm on a stack of four books measuring 8.60 cm. Real books and torches differ, so the child sets each height with the ruler.

| Lens centre above table (cm) | Ideal centre on screen above table (cm) | Lowest torch edge above table (cm) |
| ---------------------------: | --------------------------------------: | ---------------------------------: |
|                            5 |                                      15 |                               2.00 |
|                           10 |                                      10 |                               7.00 |
|                           15 |                                       5 |                              12.00 |
|                           12 |                                       8 |                               9.00 |

These are geometry checks. The 12 cm row is one example for the free choice. With equal gaps, the centre line continues the same vertical distance beyond the hole as it travelled to reach it. The [side view](drawings/rays.svg) overlays three separate trials to scale. The render leaves out the hand that steadies the torch. Beam shape, glare, room light and the steadiness of the cards and torch need a physical trial.

## 💡 Science and precautions

[University of Colorado Boulder’s pinhole demonstration](https://physicslabs.colorado.edu/demos/optics/geometrical-optics/pinhole/introducing-a-pinhole/) shows inverted images of vertically spaced LEDs. This adaptation moves one LED torch between heights. [University of Iowa’s demonstration](https://instructional-resources.physics.uiowa.edu/6a6121-pinhole-camera-pinhole-images) explains the importance of contrast in a dark room.

Use only the LED torch indoors, never sunlight. Keep the light away from faces. Never look through the hole. Switch off if dazzled or if a card falls. Check that the battery cover is secure. Only the adult uses the pointed skewer.

## 🔬 Checked science

- Light travels in straight lines, so a ray from a high torch slopes down to the hole and keeps going down.[^1] The same straight path changes the shadow of a mug when the torch rises beside it.
- A pinhole camera makes a small upside-down image.[^2]
- Each point of light makes its own inverted image point, so a higher torch gives a lower spot.[^3] Simplified: the source shows an array of LEDs, while the card moves a single torch and treats its lens as a point.
- A larger hole gives a brighter but less focused image, which is why the card uses a small 2 mm hole.[^4] Simplified: the source gives the trend only, not the 2 mm figure.
- Never aim the LED torch at anyone’s eyes.[^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Box focus camera*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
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
