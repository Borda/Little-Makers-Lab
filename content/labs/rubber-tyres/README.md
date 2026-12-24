# 🛞 Rubber tyres

Do the same toy wheels turn differently when they wear flat rubber bands? Allow about 25 minutes for ages 7–12. This version uses a removable pair of treads on a simple wheelset. The nearby wheel-size lab instead compares travel over one complete revolution.

## 🧪 Family trial

Use a clear indoor floor. The child marks a smooth board about 20 cm long and 12 cm wide while it lies flat. The start is 4 cm from one end and the observation line is 4 cm farther on. Stack books 14 cm high and rest the start end on them. An adult holds the board there until the last run ends. Fold a towel at the foot of the slope to catch the wheels.

Use clean, round plastic lids that match, with a diameter near 5 cm and enough straight side to hold a flat band. A light colour shows the marker. Align their closed tops and join them with double-sided tape between the lids. Keep the rims clear. Keep the bands and fitted rims away from your face. Stop if the support moves or a band comes away. Keep loose parts out of reach of toddlers. [NHS baby and toddler safety](https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/)

Lean a borrowed phone upright on a mug about 30 cm to the side, with its camera looking over the rim. The child starts the recording, so both hands are free for the release. Turn the arrow side to the phone and point the bold arrow straight up with the wheel centre over the start line. Release without pushing. Step through the video to the frame where the centre is at the observation line. Record the arrow's direction as a sketch, or mark “?” if the view is unclear. Slow motion gives more frames to choose from. Use the same wheels, direction, slope, starting line and release each time. Run three pairs, bare and banded. Fit one band flat and centred on each lid.

A rigid wheel rolling without slipping moves one radius per radian turned. For 4 cm and a 2.5 cm radius, that gives about 92°. The slightly larger rubber-clad wheel needs about 89° over that same distance, still near a quarter turn. A much smaller turn suggests the wheels slid downhill as well as rolled. The bands may change the result, or both versions may grip. A steeper slope makes slipping more likely, so the books rose from 12 to 14 cm. This is a gravity-driven launch on a slope, so the rotation shortfall is the useful sign. A powered car can slip by spinning faster than its body advances. [OpenStax University Physics, Rolling Motion](https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion)

The comparison drawing shows 45° for the slipping wheel as an example. It is not a measured result.

Estimated additional cost is CZK 0–10 with reused lids and borrowed board, books, towel, mug, phone, ruler and marker. No retail prices checked.

## 📐 Geometry

The [model](scripts/rubber_tyres.py) checks wheel clearance, rim contact and the two marks using the [dimensions](dimensions.yaml). Both bare and banded rims touched the board, with 4.75 and 5.18 cm side clearance respectively. The lines were 4 cm apart and the upper end stood 14 cm high. The render shows the banded wheelset at the start. The model omits deformation and friction. Real differences in grip and the ease of reading the arrow still need a family trial.

## 🔬 Checked science

- A wheel rolling without slipping turns by the distance moved divided by its radius, so 4 cm on a 2.5 cm radius is about a quarter turn.[^1] The ideal no-slip rule. The page gives the arc length; the 92 degree figure is our own division (4 / 2.5 = 1.6 radians), and the rubber bands slightly change the radius.
- When a wheel spins or skids without matching its forward motion, the contact is sliding, not rolling, so it turns by a different angle than the distance suggests.[^2] The page describes the spinning extreme (kinetic friction); it gives no number for a wheel that rolls and slips on a ramp, so 'turns less' is our reading of the arc-length rule.
- Part of friction comes from adhesive forces between surfaces, and rubber-soled shoes slip less than leather-soled ones, so rubber can grip better.[^3][^4] The page does not say rubber is rough; the card now says rubber clings to the board. Plastic lids against a board are not tested on the page.
- Small parts and loose bands are kept away from babies and toddlers because young children put small objects in their mouths.[^5]

## 📝 Changelog

- **v3.0** — Add a simpler start and a link to *Felt brake*. Redraw the illustrations in the shared style. Rearrange the picture guide into 7 steps. Add troubleshooting. Revise the question, steps, supplies, adult guidance and explanation. Update the model dimensions.
- **v2.1** — Clarify the wheel mark and how to select a video frame at the crossing.
- **v2.0** — Add family play and discovery tasks to *Rubber tyres* and revise the trial instructions.
- **v1.2** — Add adult phone filming of each run, a walkthrough drawing and checked-science sources.
- **v1.1** — Shorten the English text to fit the printable layout.
- **v1.0** — Introduce *Rubber tyres* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "the length of the outer surface that maps onto the ground is the arc length" Fetched 2026-12-15.

[^2]: University Physics Volume 1, 11.1 Rolling Motion, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/11-1-rolling-motion>. "the tires spin without the car moving forward, there must be kinetic friction between the wheels and the surface of the road" Fetched 2026-12-15.

[^3]: University Physics Volume 1, 6.2 Friction, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "rubber-soled shoes slip less than those with leather soles" Fetched 2026-12-15.

[^4]: University Physics Volume 1, 6.2 Friction, OpenStax. <https://openstax.org/books/university-physics-volume-1/pages/6-2-friction>. "Part of the friction is due to adhesive forces between the surface molecules of the two objects" Fetched 2026-12-15.

[^5]: Baby and toddler safety, NHS. <https://www.nhs.uk/baby/first-aid-and-safety/safety/baby-and-toddler-safety/>. "Keep small objects, such as buttons, coins and small toy parts, out of your baby's reach." Fetched 2026-12-15.
