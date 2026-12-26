# 📷 Box focus camera

Ages 10–12, about 45 minutes. An adult only cuts two openings with a knife. Where must the screen go to keep the picture sharp when the camera refocuses from a house outside to the window frame 1 m away? A hand magnifier is taped over a hole in the front of a large shoebox. A smaller shoebox with a tracing-paper screen slides inside it. The child slides the small box until the picture on the screen is sharp, then measures the gap between the front wall and the small box for a far and a near target.

The closest lab is the [pinhole camera](../pinhole-camera/README.md) in the same chapter. There a small hole lets through only a narrow beam from each point, so the spot lands on any screen at any distance and is never sharp or bright. Here a lens bends a wide bundle of rays from each point back to one point. The picture is bright, but sharp only at one screen distance, and that distance depends on how far away the object is. The [droplet lens](../droplet-lens/README.md) uses a lens only as a magnifier and forms no picture on a screen.

## 🧪 Family trial

Use a table 1 m from a window that shows a house or another distant object with clear edges, with no direct sunlight coming through it. Provide two shoeboxes with lids where the smaller slides inside the larger (modelled as an adult box 32 × 20 × 11.2 cm and a child's box 25 × 16 × 8.7 cm), a hand magnifier 5–8 cm across including its rim, a 15 × 7 cm piece of tracing or baking paper, sticky tape, a 30 cm ruler, a pencil, strong scissors, a few books, and a craft knife with a cutting board for the adult.

1. **Check the lens first.** Lay the ruler on the table. Hold the magnifier at zero and slide the tracing paper along the ruler behind it until the house is sharp. This needs two hands and gives the lens-to-paper distance directly. That distance is about the focal length. The box fits lenses with a focal length of 10–20 cm. Many 2–3× hand magnifiers should fall in that range (an estimate, not a survey); a much stronger or weaker lens needs a different pair of boxes.
2. **Child marks both boxes.** Draw a 13 × 5 cm cut-out on the front wall of the small box, 15 mm above the bottom and below the edge of the lid. Stand the large box with its front wall facing up, mark a cross 45 mm above the bottom, lay the magnifier on it and trace the rim. The traced line also shows where the lens goes later.
3. **Child opens the back walls.** Snip the back wall of each box at both corners, fold it down and cut along the fold with scissors. Cut the back edge off both lids.
4. **Adult cuts once.** On a board, cut the cut-out and a circle 1 cm inside the traced line.
5. **Child assembles.** Tape the tracing paper over the cut-out from inside and tape the small lid on. Tape the magnifier rim at the top and bottom, handle to one side. Close the large lid without tape, cover the glass and tape over any gap that lets light in. Lay the small box in, screen towards the lens, and close the lid.
6. **Test.** Prop the camera on books 1 m from the window frame so that both the house and the frame are in the picture. Watch the screen from behind and slide the small box until the house is sharp. Hold the small box, lift the lid, lay the ruler on the small box with zero against the inside of the front wall and read the gap at its front edge. Write a guess, refocus on the frame and measure again. Then refocus on the house. The repeat shows how much two settings of the same target differ.

The camera stays in one place, so only the target changes. When the frame is sharp, the house blurs. Keep the lens, boxes and person judging the focus the same. Each target should be lit by daylight, not the Sun.

**Why it works.** A converging lens bends the rays that leave one point of an object so that they meet again at one point behind it; a screen placed there shows a sharp, upside-down picture. The thin-lens relation 1/f = 1/u + 1/v links the object distance u, the screen distance v and the focal length f.[^1] Rays from a near object spread out more, so v grows as u shrinks. A camera with a movable lens focuses the same way.[^4]

**Safety.** A magnifier concentrates sunlight into a small, hot spot that can scorch or ignite paper and card, and the tracing paper sits close to that spot. Never aim the camera or the magnifier at the Sun, test only at a window without direct sunlight, and turn the lens away at once if a bright spot appears on the paper. Store the magnifier covered and away from windowsills. Never look at the Sun through the lens. Only the adult uses the craft knife, on a cutting board.

**Estimated budget.** About CZK 60–110: a hand magnifier for CZK 50–100, which comes off afterwards and can be reused, a sheet of tracing paper and some tape. The shoeboxes are reused. These are planning estimates with no purchases or price survey.

## 📐 Geometry

The [model](scripts/focus_box_camera.py) reads [centimetres](dimensions.yaml). It treats the magnifier as a thin lens whose centre lies 0.5 cm in front of the front wall, so the lens-to-screen distance is the measured gap plus 1.1 cm (lens offset and two 0.3 cm walls). Running `make model focus-box-camera` measured 1.40 cm of play on each side of the small box and 1.90 cm of headroom under the lid. The lens axis lies 4.50 cm above the bottom of the box, 0.2 cm above the centre of the screen cut-out. The camera stands on a 12 cm stack of books in the opening view. The model treats the listed lens size as the outer size of the rim.

| Lens rim (cm) | Hole (cm) | Lens edge above books (cm) | Lens edge below lid skirt (cm) |
| ------------- | --------- | -------------------------- | ------------------------------ |
| 5             | 3         | 2.00                       | 2.00                           |
| 7.5           | 5.5       | 0.75                       | 0.75                           |
| 8             | 6         | 0.50                       | 0.50                           |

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
- A lens forms a real image of a distant object upside down.[^1]
- Some cameras focus by moving the lens relative to the image plane. The card names only a camera with a movable lens, because many are fixed.[^4]
- Keep the magnifier out of direct sunlight because it can concentrate sunlight enough to ignite combustible material such as paper.[^3]

## 📝 Changelog

- **v4.1** — Bring the build closer in the opening picture.
- **v4.0** — Add a simpler start and a link to *Arrow behind a glass*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v3.0** — Show the screen, alignment and focusing sequence in eight steps.
- **v2.0** — Add family play and discovery tasks to *Box focus camera* and revise the trial instructions.
- Source the ignition precaution for focused sunlight.
- **v1.0** — Introduce *Box focus camera* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: 2.5: Thin Lenses, LibreTexts (OpenStax University Physics, Volume 3). <https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/02%3A_Geometric_Optics_and_Image_Formation/2.05%3A_Thin_Lenses>. "An object much farther than the focal length f from the lens should produce an image near the focal plane" Fetched 2026-12-15.

[^4]: 2.7: The Camera, LibreTexts (OpenStax University Physics, Volume 3). <https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/02%3A_Geometric_Optics_and_Image_Formation/2.07%3A_The_Camera>. "Conventional point-and-shoot cameras often use a movable lens to change the lens-to-image distance." Fetched 2026-12-23.

[^2]: 2.5: Thin Lenses, LibreTexts (OpenStax University Physics, Volume 3). <https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax)/02%3A_Geometric_Optics_and_Image_Formation/2.05%3A_Thin_Lenses>. "As the object approaches the focal plane, the image distance diverges to positive infinity." Fetched 2026-12-15.

[^3]: Wildfire Investigation, National Interagency Fire Center, "Refraction - magnification". <https://www.nifc.gov/fire-information/fire-prevention-education-mitigation/wildfire-investigation>. "Avoid focusing convex glass lens, curved mirror, or magnifying glass on dry objects." Fetched 2026-12-16.
