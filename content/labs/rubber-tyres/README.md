# 🛞 Rubber tyres

Do the same toy wheels slip less when they wear flat rubber bands? Allow about 25 minutes for ages 7–12. This version uses a removable pair of treads on a simple wheelset. The nearby wheel-size lab instead compares travel over one complete revolution.

## 🧪 Family trial

Use a clear indoor floor. An adult supports a smooth board about 20 cm long and 12 cm wide so its top end sits 12 cm above the floor. Use a firm book or secure stack. Fold a towel at the foot of the slope to catch the wheels. Use clean, round plastic lids that match, with a diameter near 5 cm and enough straight rim to hold a flat band. Align their closed faces and join them with double-sided tape between the lids. Keep the rims clear. Keep the bands and fitted rims away from your face. Stop if the support moves or a band comes away. Keep loose parts out of reach of toddlers. [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

Put the start line about 4 cm below the upper end and the observation line 4 cm farther down. Point a bold radial arrow towards the sky from the visible centre. Release from the line without pushing. Watch from the side to see the arrow at the instant the centre passes the observation line. If you have a camera, set it down beside the ramp for slow-motion playback. A second observer can watch the lines while the first watches the arrow. Use the same wheels, direction, slope, starting spot and release each time. Run three pairs, bare and banded. Fit one band flat and centred on each rim. Record the arrow's direction as a sketch or mark “?” if the view is unclear.

A rigid wheel rolling without slipping moves one radius per radian turned. For 4 cm and a 2.5 cm radius, that gives about 92°. The slightly larger rubber-clad wheel needs about 89° over that same distance, still near a quarter turn. A much smaller turn suggests the wheels slid downhill as well as rolled. The bands may change the result, or both versions may grip. This is a gravity-driven launch on a slope, so the rotation shortfall is the useful sign. A powered car can slip by spinning faster than its body advances. [OpenStax University Physics, Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion)

Estimated additional cost is CZK 0–10 with reused lids and borrowed board, book, towel, ruler and marker. No retail prices checked.

## 📐 Geometry

The [model](scripts/rubber_tyres.py) checks wheel clearance, rim contact and the two marks using the [dimensions](dimensions.yaml). Both bare and banded rims touched the board, with 4.75 and 5.18 cm side clearance respectively. The lines were 4 cm apart. The render shows the banded wheelset at the start. The model omits deformation and friction. Real differences in grip and the ease of reading the arrow still need a family trial.

## 📝 Changelog

- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber tyres* with Czech and English instructions, printable illustrations and a 3D assembly model.
