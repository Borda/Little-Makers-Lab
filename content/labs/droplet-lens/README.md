# 🔍 Water Drop Magnifier

Compare the apparent size of two matching handwritten letters through a dry sheet of clear plastic, one drop and two drops joined into one dome. The second letter provides an adjacent, dry reference throughout. Unlike the [pinhole camera](../pinhole-camera/README.md), which traces light through a small opening, this card explores how a curved water surface changes the apparent size of a nearby letter.

## 🧪 Family trial

Keep the target, support height, viewing position and light fixed. Record a relative size for each trial, then compare the results with the predictions. If water spreads into a film or blurs both letters, wipe it off and try again with a smaller first drop. A bigger drop may have a different curvature, so the two wet trials have no prescribed ranking. Shape and visible magnification need a physical trial.

Work at an indoor table under diffuse light. Move away from direct sun or pause the test. Use a smooth-edged, rigid piece of clear packaging. An adult helps with water and wipes up spills. Reuse the packaging and ordinary household supplies. Estimated consumables cost CZK 0–10 and tools CZK 0 when borrowed or already available. No purchases were made.

## 📐 Model

The [geometry check](scripts/droplet_lens.py) measured a 0.70 cm air gap from paper to the underside of the plastic and a 1.00 cm centre-to-centre separation between the two identical marks. The example one-drop and two-drop meshes are 0.52 and 0.68 cm across and 0.135 and 0.170 cm high. Both sit on the plastic above the left mark and clear the right mark. The front and rear pencil faces support a 5 × 3 cm plastic sheet. The saved model shows one drop. These dimensions depict a plausible assembly and drop profiles. Optical performance and child use are pending.

## 📚 Sources

- The Institute of Physics supplies the spoon-and-plastic setup and top-down view. The Exploratorium gives the different-sized droplet comparison. This card adds a shared raised platform, a dry baseline and a matching mark beside the drop. [IOPSpark Mini Magnifier](https://spark.iop.org/mini-magnifier), [Exploratorium Exploratopia](https://annex.exploratorium.edu/exploratopia/activity_curves.html).
- Science Buddies explains how the convex water surface redirects light and why drop geometry affects the view. [Science Buddies water-drop lens](https://www.sciencebuddies.org/stem-activities/water-drop-lens).
- Fire service guidance supports keeping lenses out of direct sun. [Hereford and Worcester Fire and Rescue Service](https://www.hwfire.org.uk/advice/safety-in-the-home/window-and-mirror-fire-safety/).

## 🔬 Checked science

- The curved surface of a lens is what bends light.[^1]
- A drop of water on plastic curves outwards and works as a magnifying lens.[^2]
- Bending of light at a surface (refraction) makes lenses and magnifying glasses possible.[^3]
- A lens in direct sun is a fire risk.[^4] Simplified: the page names glass objects and mirrors, not water drops, so “stop in direct sun” is a cautious choice.

## 📝 Changelog

- **v1.1** — Add checked-science sources for water-drop lenses and the direct-sun fire warning.
- **v1.0** — Introduce *Water Drop Magnifier* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Water drop magnifier from Exploratopia, Exploratorium. <https://annex.exploratorium.edu/exploratopia/activity_curves.html>. "The surface of the lens is the most important part because that’s what bends light as it moves into and out of the lens." Fetched 2026-12-15.

[^2]: Water drop magnifier from Exploratopia, Exploratorium. <https://annex.exploratorium.edu/exploratopia/activity_curves.html>. "You just made yourself a bunch of convex, or magnifying, lenses." Fetched 2026-12-15.

[^3]: Refraction of light, Science Learning Hub, University of Waikato. <https://www.sciencelearn.org.nz/resources/49-refraction-of-light>. "This bending by refraction makes it possible for us to have lenses, magnifying glasses, prisms and rainbows." Fetched 2026-12-15.

[^4]: Window and Mirror Fire Safety, Hereford and Worcester Fire and Rescue Service. <https://www.hwfire.org.uk/advice/safety-in-the-home/window-and-mirror-fire-safety/>. "it is dangerous to leave glass objects, like magnifying mirrors, too close to windows" Fetched 2026-12-15.
