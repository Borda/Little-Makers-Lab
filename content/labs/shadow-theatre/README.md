# 🔦 Shadow theatre

## 🧸 Family trial

Can a viewer recognise a seated animal from its shadow? A cereal box becomes the theatre, so the frame hides the toy and the torch from the audience. The child tapes the open end shut and uses the width of the ruler, about 3 cm, to draw an even frame on the front. An adult cuts three sides of the window and three edges of the back with scissors. No piece comes loose. The window swings up about its top line and becomes the gable. The back swings down about its bottom edge and becomes the stage floor. The child trims two corners, glues the gable to the strip above the fold and keeps the glue off the fold itself. The same ruler gauge trims the A4 sheet to about 26.7 × 18 cm, so it fits inside the box and covers the window. The long offcut makes two curtains.

Use a level indoor table in a dim room. Lay a 30 cm ruler on the stage floor from the middle of the paper away from the audience, with zero at the paper. Seat a 10 cm toy with two distinct ears on 8 cm and leave the ruler under it. An adult lays a wide-beam AA torch with its lens at the end of the ruler and switches it on. The ruler keeps both distances fixed while the toy turns.

Turn only the toy. Start facing the paper, turn halfway towards a side view and finish in profile. Predict and count distinct ear shapes in each shadow. Count two ears that merge into a single bump as one visible shape. Ask the viewer to name the animal after all three views. This is a game for one viewer, so a later guess can draw on earlier clues. The ear count gives a separate observation to compare. If the floor springs up, press its fold flat and let the ruler and the toy hold it. If the shadow is pale, darken the room.

The simpler start needs only the sheet, folded over by a palm’s width at both short ends and stood up like open doors. It gives the same shadows but falls more easily.

Allow about 30–55 minutes. An earlier desk estimate was shorter: 4 for the frame, 6 for the adult’s cuts, 10 for the gable, paper and screen, 5 for the curtains, 4 to set the stage and 6 for the test. The adult’s cuts and torch take about a fifth of that time. A child of seven may need the ruler held still while drawing. Estimated additional cost is CZK 0 with an empty box, a spare sheet and an existing or borrowed toy, torch with batteries, ruler, pencil, crayons, glue, tape and scissors. No purchase or family trial has been recorded.

## 📐 Geometry

The [model](scripts/shadow_theatre.py) uses the [dimensions](dimensions.yaml) to check a box of 30 × 20 × 7 cm with a 24 × 14 cm window, 3 cm above the table. The lens and toy centre are 30 cm and 8 cm from the paper. The assembled bear rests on a ruler 2 mm thick on the stage floor and clears the paper and torch in every pose. The light enters through the open back, below the roof and between the ends, so the box casts no shadow of its own on the window. The opening shows the audience side with the bear facing the paper, so it does not show the sideways result. The shadows in the drawings are projected from the same shapes and distances. The bottom strip of the frame hides the lowest 3 cm of the shadow, below the head and ears.

| Pose               | Upper shadow edge above table (cm) | Gap to the top of the window (cm) | Gap to the nearest side of the window (cm) |
| ------------------ | ---------------------------------: | --------------------------------: | -----------------------------------------: |
| Facing the screen  |                              13.37 |                              3.63 |                                       7.44 |
| Halfway            |                              14.30 |                              2.70 |                                       6.84 |
| Sideways           |                              14.76 |                              2.24 |                                       6.51 |
| Back to the screen |                              13.37 |                              3.63 |                                       7.32 |

Fronts from 28 × 19 cm to 31 × 21 cm also work. The smallest leaves 1.24 cm above the highest shadow. The trimmed paper overlaps the frame by at least 0.85 cm on every side.

By calculation from the areas of card, the box tips forward only beyond 16.8°, compared with 6.6° for the folded sheet. The toy on the floor adds to that. This is a comparison of weight and base, not a trial.

These fit checks project mesh vertices from an ideal point just in front of the lens. The table intercepts the bottom of the shadow at the feet. Check the glued gable, how flat the floor lies, paper translucency, beam coverage, visible ears and audience guesses with real materials. The illustration cannot establish those outcomes.

## 💡 Sources and precautions

[The University of Waikato’s Science Learning Hub](https://www.sciencelearn.org.nz/resources/2771-light-and-shadows) explains how an opaque object blocks light and forms a shadow. This activity uses a seated toy and a translucent screen. The angle changes which parts block the same paths through the beam.

Never look into the light or aim it at eyes. An adult checks that the battery cover is secure and switches off the torch if the theatre falls or anyone is dazzled. The adult also makes the starting holes and all cuts in the box.

## 🔬 Checked science

- An opaque object stops light, so a shadow forms behind it.[^1] The bear is the opaque object.
- Light travels in straight lines, so the shadow follows the outline the bear presents to the torch.[^2]
- The shape of the object decides the shape of its shadow, so turning the bear changes the ears you see.[^3]
- A point-like light gives a sharp shadow.[^4] Simplified: the torch is a wide beam, not a point, so real shadow edges are softer than the card model.
- Never aim the LED torch at anyone’s eyes.[^5]

## 📝 Changelog

- **v4.1** — Add the snout to the side shadow of the bear.

- **v4.0** — Turn a cereal box into the theatre. Glue the paper screen behind a window, raise the cut panel as a gable, fold the back down as a stage floor and add paper curtains. Keep the folded sheet as the simpler start. Redraw the picture guide in 8 steps and update the model, supplies and time. Set the time to 30–55 minutes. Set the ages to 7–12.

- **v3.0** — Add a simpler start and a link to *Growing shadows*. Redraw the illustrations in the shared style. Rearrange the picture guide into 6 steps. Add troubleshooting. Revise the steps, supplies, adult guidance and explanation. Update the model dimensions.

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
