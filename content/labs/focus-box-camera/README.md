# 📷 Box focus camera

Ages 10–12 with an adult, about 45 minutes. Where must the screen go to keep the picture sharp when the camera turns from the view outside a window to the window frame 1 m away? A hand magnifier is taped over a hole in the front of a large shoebox. A smaller shoebox with a tracing-paper screen slides inside it. The child slides the small box until the picture on the screen is sharp, then measures the gap between the front wall and the small box for a far and a near target.

The closest lab is the [pinhole camera](../pinhole-camera/README.md) in the same chapter. There a small hole lets through only a narrow beam from each point, so the spot lands on any screen at any distance and is never sharp or bright. Here a lens bends a wide bundle of rays from each point back to one point. The picture is bright, but sharp only at one screen distance, and that distance depends on how far away the object is. The [droplet lens](../droplet-lens/README.md) uses a lens only as a magnifier and forms no picture on a screen.

## 🧪 Family trial

Use a room with a window that shows a distant view such as houses or trees, with no direct sunlight coming through it. Provide two shoeboxes where the smaller slides inside the larger (modelled as an adult box 32 × 20 × 11.2 cm and a child's box 25 × 16 × 8.7 cm with their lids on), a hand magnifier with a 5–8 cm glass, a 15 × 7 cm piece of tracing or baking paper, sticky tape, a 30 cm ruler, a pencil, and a craft knife with a cutting board for the adult.

1. **Check the lens first.** Stand about 3 m from the window. Hold the magnifier with a sheet of paper behind it and move the paper until the view outside is sharp on it. The lens-to-paper distance is about the focal length. The box fits lenses with a focal length of 10–20 cm. Many 2–3× hand magnifiers should fall in that range (an estimate, not a survey); a much stronger or weaker lens needs a different pair of boxes.
2. **Small box.** Tape the lid shut. The adult cuts off the back end and cuts a 13 × 5 cm window in the front end, 1.5 cm above the bottom and below the edge of the lid. The child tapes the tracing paper over the window from inside.
3. **Large box.** The child stands the small box with its window against the front end of the large box and marks the centre of the window. The adult cuts a circle there 1.5 cm smaller than the magnifier glass (6 cm for a 7.5 cm glass) and cuts off the back end of the box and the back edge of its lid.
4. **Lens.** Tape the magnifier rim flat over the circle from outside, with the handle to one side. From the back, light should come in only through the glass.
5. **Assemble.** Slide the small box in, window first, and put the lid on. It should slide with a light push and stay where it is left.
6. **Test.** Put the camera on a table 3 m from the window, lens towards it. Write a guess, then look into the small box from behind and slide it until the view outside is sharp. Lift the lid without moving the boxes and measure the gap from the inside of the front wall to the front of the small box. Repeat with the camera 1 m from the window frame, focusing on the frame, then outside again. The repeat shows how much two settings of the same target differ.

Keep the lens, boxes, table height and person judging the focus the same. Only the distance to the target changes. Each target should be lit by daylight, not the Sun.

**Why it works.** A converging lens bends the rays that leave one point of an object so that they meet again at one point behind it; a screen placed there shows a sharp, upside-down picture. The thin-lens relation 1/f = 1/u + 1/v links the object distance u, the screen distance v and the focal length f (E. Hecht, *Optics*, chapter on geometrical optics). Rays from a near object spread out more, so v grows as u shrinks. A camera focuses the same way by moving its lens relative to the sensor. The eye differs: it changes the shape of its lens instead.

**Safety.** A magnifier concentrates sunlight into a small, hot spot that can scorch or ignite paper and card, and the tracing paper sits close to that spot. Never aim the camera or the magnifier at the Sun, test only at a window without direct sunlight, and stop if a bright spot appears on the screen. Store the magnifier covered and away from windowsills. Never look at the Sun through the lens. Only the adult uses the craft knife, on a cutting board.

**Estimated budget.** About CZK 60–110: a hand magnifier for CZK 50–100, which comes off afterwards and can be reused, a sheet of tracing paper and some tape. The shoeboxes are reused. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/focus_box_camera.py) reads [centimetres](dimensions.yaml). It treats the magnifier as a thin lens whose centre lies 0.5 cm in front of the front wall, so the lens-to-screen distance is the measured gap plus 1.1 cm (lens offset and two 0.3 cm walls). Running `make model focus-box-camera` measured 1.40 cm of play on each side of the small box and 1.90 cm of headroom under the lid. The lens axis lies 4.30 cm above the table, at the centre of the screen window.

| Lens glass (cm) | Hole (cm) | Lens edge above table (cm) | Lens edge below lid skirt (cm) |
| --------------- | --------- | -------------------------- | ------------------------------ |
| 5               | 3.5       | 1.80                       | 2.20                           |
| 7.5             | 6         | 0.55                       | 0.95                           |
| 8               | 6.5       | 0.30                       | 0.70                           |

The handle sticks out 3.5 cm beside the box. For each focal length the model slides the small box to the sharp position for an object 10 m away (outside) and 1 m away (the frame) and measures the result.

| Focal length (cm) | Target | Lens to screen (cm) | Gap on the card (cm) | Small box sticking out (cm) | Overlap inside (cm) |
| ----------------- | ------ | ------------------- | -------------------- | --------------------------- | ------------------- |
| 10                | 10 m   | 10.10               | 9.00                 | 2.6                         | 22.7                |
| 10                | 1 m    | 11.11               | 10.01                | 3.6                         | 21.7                |
| 15                | 10 m   | 15.23               | 14.13                | 7.7                         | 17.6                |
| 15                | 1 m    | 17.65               | 16.55                | 10.1                        | 15.2                |
| 20                | 10 m   | 20.41               | 19.31                | 12.9                        | 12.4                |
| 20                | 1 m    | 25.00               | 23.90                | 17.5                        | 7.8                 |

The model requires at least 2 cm of the small box outside to grip and at least 7 cm inside for a straight slide. The screen moves back by 1.01 cm (f = 10 cm), 2.42 cm (f = 15 cm) and 4.59 cm (f = 20 cm) between the far and near targets. The opening view shows the f = 15 cm lens focused on a window frame 1 m away.

The checks establish static fit and the ideal thin-lens positions. Picture brightness, how sharply a child can judge focus, the real focal length of a given magnifier, lens faults, and completion by a child need a physical trial. No family results are recorded.

## 🔬 Checked science

- A lens focuses a far-away object close to its focal plane.[^1] This is the thin-lens idealisation; a real magnifier has lens faults and its focal length differs a little from the label.
- As the object comes nearer, the sharp picture moves farther behind the lens, so the screen must move back to refocus.[^2] The page treats a thin lens; the card numbers are the ideal values.
- Keep the magnifier out of direct sunlight because it can concentrate sunlight enough to ignite combustible material such as paper.[^3]

## 📝 Changelog

- **v3.0** — Show the screen, alignment and focusing sequence in eight steps.
- **v2.0** — Add family play and discovery tasks to *Box focus camera* and revise the trial instructions.
- Source the ignition precaution for focused sunlight.
- **v1.0** — Introduce *Box focus camera* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2.5: Thin Lenses, LibreTexts (OpenStax University Physics, Volume 3). <https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/02%3A_Geometric_Optics_and_Image_Formation/2.05%3A_Thin_Lenses>. "An object much farther than the focal length f from the lens should produce an image near the focal plane" Fetched 2026-12-15.

[^2]: 2.5: Thin Lenses, LibreTexts (OpenStax University Physics, Volume 3). <https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/02%3A_Geometric_Optics_and_Image_Formation/2.05%3A_Thin_Lenses>. "As the object approaches the focal plane, the image distance diverges to positive infinity." Fetched 2026-12-15.

[^3]: Wildfire Investigation, National Interagency Fire Center, "Refraction - magnification". <https://www.nifc.gov/fire-information/fire-prevention-education-mitigation/wildfire-investigation>. "Avoid focusing convex glass lens, curved mirror, or magnifying glass on dry objects." Fetched 2026-12-16.
