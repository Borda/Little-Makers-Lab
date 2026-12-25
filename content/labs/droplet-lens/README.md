# 🔍 Water Drop Magnifier

Compare the apparent size of two matching handwritten letters through a dry sheet of clear plastic, one drop and two drops joined into one dome. The second letter provides an adjacent, dry reference throughout. Unlike the [pinhole camera](../pinhole-camera/README.md), which traces light through a small opening, this card explores how a curved water surface changes the apparent size of a nearby letter.

## 🧪 Family trial

Keep the letters, coins, viewing position and light fixed. The child draws the left letter as large as it looks after each trial and compares the drawings with the predictions. Younger children can use two marker dots in place of letters. If water spreads into a puddle, dry the plastic and start with one small drop. If the drop lands beside the letter, slide the plastic over the coins. A bigger drop may have a different curvature, so the two wet trials have no prescribed ranking. Shape and visible magnification need a physical trial.

Work at an indoor table out of direct sun. Use a smooth-edged, flat piece of clear packaging. A bottle cap holds only a little water. An adult fills it, holds the plastic for the first drop and wipes up spills. Reuse the packaging and ordinary household supplies. Estimated consumables cost CZK 0–10 and tools CZK 0 when borrowed or already available. No purchases were made.

## 📐 Model

The [geometry check](scripts/droplet_lens.py) measured a 0.20 cm air gap from paper to the underside of the plastic, a 2.00 cm centre-to-centre separation between the two identical 0.2 cm marks and 3.50 cm between the coins. The example one-drop and two-drop meshes are 0.60 and 0.78 cm across and 0.22 and 0.26 cm high. Both sit on the plastic above the left mark and clear the right mark. Two 2.1 cm coins support the 8 × 5 cm plastic sheet. The saved model shows the dry start beside a cap of water, so the opening does not show the result. These dimensions depict a plausible assembly and drop profiles. Optical performance and child use are pending.

### Why coins hold up the sheet

A ray calculation for the two example drops, viewed from 30 cm above, set the support height. It assumes smooth spherical caps and has not been checked against real drops.

| Air gap (cm)      | Apparent size, one drop (× real size) | Apparent size, two joined drops (× real size) | Widest letter that fits, one drop (mm) |
| ----------------- | ------------------------------------- | --------------------------------------------- | -------------------------------------- |
| 0, sheet on paper | 1.3                                   | 1.2                                           | 4 to 5                                 |
| 0.2, coins        | 1.8                                   | 1.5                                           | 2 to 3                                 |
| 0.7, pencils      | not usable, close to the focus        | 3.7                                           | none                                   |

With the pencils used in earlier versions, the smaller drop showed only a blurred fragment of a letter. One coin at each end keeps a whole 2 mm letter in view. The oldest children's challenge removes the coins, which lowers the calculated size.

## 📚 Sources

- [Exploratopia at the Exploratorium](https://annex.exploratorium.edu/exploratopia/activity_curves.html) compares different-sized drops on plastic wrap and explains how the curved surface bends light.[^1][^2] This card uses a fingertip, a shared raised platform, a dry baseline and a matching mark beside the drop.
- Fire service guidance supports keeping lenses out of direct sun. [Hereford and Worcester Fire and Rescue Service](https://www.hwfire.org.uk/advice/safety-in-the-home/window-and-mirror-fire-safety/).

## 🔬 Checked science

- The curved surface of a lens is what bends light.[^1]
- A drop of water on plastic curves outwards and works as a magnifying lens.[^2]
- Bending of light at a surface (refraction) makes lenses and magnifying glasses possible.[^3]
- A lens in direct sun is a fire risk.[^4] Simplified: the page names glass objects and mirrors, not water drops, so “stop in direct sun” is a cautious choice.

## 📝 Changelog

- **v3.1** — Redraw the walkthrough.
- **v3.0** — Add a simpler start and a link to *Pebble sorting key*. Redraw the illustrations in the shared style. Add a picture guide of 6 steps and troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.0** — Add family play and discovery tasks to *Water Drop Magnifier* and revise the trial instructions.
- **v1.1** — Replace inaccessible sources for *Water Drop Magnifier* and update the supporting notes.
- **v1.1** — Add checked-science sources for water-drop lenses and the direct-sun fire warning.
- **v1.0** — Introduce *Water Drop Magnifier* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Water drop magnifier from Exploratopia, Exploratorium. <https://annex.exploratorium.edu/exploratopia/activity_curves.html>. "The surface of the lens is the most important part because that’s what bends light as it moves into and out of the lens." Fetched 2026-12-15.

[^2]: Water drop magnifier from Exploratopia, Exploratorium. <https://annex.exploratorium.edu/exploratopia/activity_curves.html>. "You just made yourself a bunch of convex, or magnifying, lenses." Fetched 2026-12-15.

[^3]: Refraction of light, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/49-refraction-of-light>. "This bending by refraction makes it possible for us to have lenses, magnifying glasses, prisms and rainbows." Fetched 2026-12-15.

[^4]: Window and Mirror Fire Safety, Hereford and Worcester Fire and Rescue Service. <https://www.hwfire.org.uk/advice/safety-in-the-home/window-and-mirror-fire-safety/>. "it is dangerous to leave glass objects, like magnifying mirrors, too close to windows" Fetched 2026-12-15.
