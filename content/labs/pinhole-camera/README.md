# 🔦 Indoor pinhole camera

Can a spot on a screen move down as a torch moves up? In [Shadow theatre](../shadow-theatre/README.md) the child studies the outline a toy blocks. Here a small opening selects the light that reaches the screen. The child follows the position of a bright source in its image.

## 🧪 Family trial

Use a table in a room that can be darkened. Build the camera in good light from a shoebox of about 32 × 20 × 11 cm. The box stays whole and keeps its floor and all four walls. The child covers one short wall with black card and joins its corners with two lines. They cross in the middle, so another box size works too. With the box standing on its other end, an adult pushes a skewer through the crossing into the empty box and turns it until the hole is 2 mm wide. This is the only planned adult job. If a long wall is glued double, an adult finishes that cut.

The child cuts one slit from the rim to the floor in each long wall, 15 cm behind the black end. The lid is cut across at 15 cm. The short piece shades the front chamber and ends just before the slits. The other piece becomes an open tray for the torch. The screen is baking paper taped over a U-shaped frame of cereal box card. The frame drops into both slits, stands on the floor of the box and lifts out again for measuring.

1. Put books under the camera until the hole is 10 cm above the table. Tape the torch into the tray with its glass over the cut edge. Lay the tray on more books with the glass 30 cm in front of the hole and its middle 10 cm above the table.
2. Darken the room and switch on. Sit behind the camera and look down over its back wall at the paper. Mark the middle of the spot with a pen and write the torch height beside the mark. Look only at the paper.
3. Switch off. Draw a cross where you expect the next spot. Repeat at 15 cm and 5 cm. Keep the distances, the torch and the room lighting the same and change only the books under the tray.
4. If the beam misses the hole, tilt the torch towards it and keep the middle of the glass at the same height. The straight path from the glass through the hole stays the same. If the screen leans, tape both ends of the frame to the box.
5. With the room lights on, lift out the screen. Measure every mark and cross up from the bottom edge of the frame. For the last challenge the child chooses a height between 5 and 15 cm and measures how far the guess was from the spot. For a simpler start one person slowly lifts the torch by hand and the other points to the spot.

The first height puts the torch level with the hole, so the first spot gives a reference without revealing the direction of travel. The spot is an image of the glowing torch face and is about half as wide as the head, so the child marks its middle.

Allow 30–60 minutes. A quick twelve-year-old needs about 32 minutes: 19 for the build, 4 for setting up, 7 for the test with measuring and 2 for putting away. A slow seven-year-old needs about 58 minutes: 35, 7, 13 and 3. Both are desk estimates. Estimated additional cost is CZK 0 with a shoebox, a cereal box, leftover card and baking paper, plus an existing or borrowed torch, books, scissors, ruler, pencil and pen. No purchases, print tests, physical builds or child trials have been recorded.

## 📐 Geometry

The [Blender model](scripts/pinhole_camera.py) checks the [dimensions](dimensions.yaml) and keeps the 10 cm trial in the scene. The circular cut passes the black card and the box wall and measured 2 mm across at 10 cm above the table. The frame stuck out 1.70 cm beside each lid rim and rose 1.00 cm above the rim of the box. The lid ended 0.28 cm in front of it. At each lens height the centre line cleared the opening and hit the paper. The illustrative full beam angle of 48° covered the opening at all four heights.

The distance from the torch to the hole is twice the distance from the hole to the screen. The spot therefore moves half as far as the torch, and all three spots fit inside a box 11.2 cm high. With equal distances the outer spots would land outside the box.

The example torch has a 6 cm head and a 2.8 cm handle. Two, four and six example books under the tray bring the middle of the glass to 5, 10 and 15 cm. Two books of 4.40 cm lift the camera. Real books, boxes and torches differ, so the child sets each height with the ruler.

| Lens centre above table (cm) | Ideal centre on screen above table (cm) | Ideal centre above bottom edge of frame (cm) | Lowest torch edge above table (cm) |
| ---------------------------: | --------------------------------------: | -------------------------------------------: | ---------------------------------: |
|                            5 |                                   12.50 |                                         7.90 |                               2.00 |
|                           10 |                                   10.00 |                                         5.40 |                               7.00 |
|                           15 |                                    7.50 |                                         2.90 |                              12.00 |
|                           12 |                                    9.00 |                                         4.40 |                               9.00 |

These are geometry checks. The 12 cm row is one example for the free choice. The whole spot, 3.30 cm wide, stayed in the window at every height with at least 0.25 cm to spare. An eye 50 cm behind the black end saw the middle of every spot from 26 to 45 cm above the table without a wall or the lid in the way. A box lower than 11 cm would hide the lower rim of the lowest spot, while its middle stays visible down to 10 cm.

The [side view](drawings/rays.svg) overlays three separate trials to scale. The painted spot in the render stands for the light and its brightness was not calculated. Cutting a real shoebox wall, the stiffness of the cut box, the fit of the frame in its slits, beam shape, room light and the brightness of the spot on baking paper need a physical trial.

## 💡 Science and precautions

[University of Colorado Boulder’s pinhole demonstration](https://physicslabs.colorado.edu/demos/optics/geometrical-optics/pinhole/introducing-a-pinhole/) shows inverted images of vertically spaced LEDs. This adaptation moves one LED torch between heights. [University of Iowa’s demonstration](https://instructional-resources.physics.uiowa.edu/6a6121-pinhole-camera-pinhole-images) explains the importance of contrast in a dark room.

Use only the LED torch indoors, never sunlight. Keep the light away from faces. Never look through the hole at the torch. The child checks the new hole by daylight from inside the box, before the torch is used. Switch off if dazzled. Check that the battery cover is secure. Only the adult uses the pointed skewer.

## 🔬 Checked science

- Light travels in straight lines, so a ray from a high torch slopes down to the hole and keeps going down.[^1] The same straight path changes the shadow of a mug when the torch rises beside it.
- A pinhole camera makes a small upside-down image.[^2]
- Each point of light makes its own inverted image point, so a higher torch gives a lower spot.[^3] Simplified: the source shows an array of LEDs, while the card moves a single torch and treats its lens as a point.
- A larger hole gives a brighter but less focused image, which is why the card uses a small 2 mm hole.[^4] Simplified: the source gives the trend only, not the 2 mm figure.
- Never aim the LED torch at anyone’s eyes.[^5]

## 📝 Changelog

- **v4.0** — Rebuild *Indoor pinhole camera* as a shoebox camera with a black end, a baking paper screen in two slits and a short lid. Tape the torch into the rest of the lid and set it 30 cm from the hole. Extend the picture guide to 8 steps and set the time to 30–60 minutes.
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
