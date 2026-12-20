# 👻 Ghost in a box

## 🔦 Family trial

Set the shoebox on a steady indoor table in a dim room, its opening facing you. Lay a small white cut-paper figure just in front of the opening, face up and with its head towards you. Fold dark card to stand about 3 cm high between the viewer and the figure. Lean the clear plastic lid above the figure. Rest its lower edge on the bottom of the box and keep the high edge closer to you. Look through the lid just above the card. The card should hide the figure from your direct view.

Use the same torch, angle, room lights, setup and viewer position throughout. Compare the view with the torch off, on, then off again. An adult aims the torch from the side only onto the white figure. If the box is bright or a lamp reflects in the lid, turn the setup away from the lamp before starting the series. If the ghost disappears from the box when you move your head, return to the original viewing height. The third trial checks whether the effect reverses when the light goes off.

Estimated additional cost is CZK 0–10 using a recycled shoebox, white and dark paper offcuts, a clear lid from food packaging and a household torch. The lid should be smooth and flat, without texture in the middle. No purchases recorded.

## 📐 Geometry

The [model](scripts/ghost_box.py) checks lid fit and traces rays from the [dimensioned](dimensions.yaml) white silhouette to a fixed viewer. The 4.36 cm tall virtual outline lies 2.24 cm inside the box. Reflected rays clear the dark baffle and stay at least 6.02 cm inside the lid rim while the direct view of the figure is blocked. The studio render shows a view from slightly above so the apparatus and the reflection can appear together. The lid material in the illustration uses a fixed reflection coefficient for print. Real brightness and visibility vary with the lid, beam and room lighting.

## 💡 Sources and precautions

The [History of Science Museum’s Pepper’s Ghost](https://www.hsm.ox.ac.uk/files/re-createpeppersghostsmallfilepdf#page=1) demonstrates a reflected figure and a darkened box. This version uses a flat clear lid and compares the same view as the torch is switched on and off. [Ontario Science Centre](https://www.ontariosciencecentre.ca/science-at-home/diy-science-fun/haunted-hologram) explains how clear plastic can reflect light for the illusion.

Use a clean plastic lid and check its edges. The adult steadies it. Keep the visible-light torch pointed at the paper. Stop if dazzled or if the lid slips. Turn the room lights on before moving away from the table. [Swiss Federal Office of Public Health guidance on LED torches](https://www.bag.admin.ch/en/light-lighting-and-screens).

## 🔬 Checked science

- A flat clear plate both reflects an image and lets you see an object behind it, so the reflection seems to sit among the things behind the glass.[^1] The plastic lid reflects far less than a half-silvered mirror, so the ghost is faint and the room must be dim.[^2]
- A partially reflecting plate lets some light through and reflects some back.[^2] A shop window works the same way. How strongly you see your reflection depends on the light on either side.[^3]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Ghost in a box* and revise the trial instructions.
- Source the shop-window transmission and reflection analogy.
- **v1.2** — Add an adult-held lid step, a 20 × 5 cm strip and checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Ghost in a box* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Cold Candle, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/cold-candle/>. "A glass plate reflects the flame of a lit candle so that it appears to coincide with an unlit candle behind the glass." Fetched 2026-12-15.

[^2]: Half-silvered Mirror, Physics Undergraduate Laboratories, University of Colorado Boulder. <https://physicslabs.colorado.edu/demos/optics/geometrical-optics/reflection-from-flat-surfaces/half-silvered-mirror/>. "A half-silvered mirror simultaneously reflects and transmits light." Fetched 2026-12-15.

[^3]: Learning by Doing: Science Activity Book for Class VIII, Central Board of Secondary Education, p. 25. <https://www.cbse.gov.in/publications/science_activity_class_viii.pdf#page=34>. "If you look into the large windows of a store or office building during the day, you will see a reflection of yourself" Fetched 2026-12-16.
