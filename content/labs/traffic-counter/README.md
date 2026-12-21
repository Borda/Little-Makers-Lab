# 🚦 Mechanical traffic counter

Ages 7–12 with an adult, about 35 minutes. Does a long car move the counter further than a short one? The child builds a card wheel with eight teeth, a lever with a wedge and a toothpick, then lets toy cars pass. Each pass should push the wheel by one tooth, so the number on the wheel is the count of cars. The child predicts the number after four short cars and after four long cars, then compares it with their own count. The [cardboard ratchet](../cardboard-ratchet/README.md) shows why a toothed wheel turns only one way. Here the same idea stores a count that a passing car adds to. The [traffic lights](../traffic-lights/README.md) card follows a remembered state on paper. This lab keeps one in a wheel.

## 🧪 Family trial

Use an indoor table or floor with a clear 40 cm run for the car. Provide a 20 × 13 cm piece of corrugated card about 3 mm thick, a paper circle Ø 6 cm, one split pin, one toothpick, tape, scissors, a pencil, a 30 cm ruler and two toy cars 3 cm wide and 6 cm long. Tape two cars end to end for the long car.

1. Fold the paper circle in half three times and trace it on the card. Measure 6 mm in from the edge on each fold and draw eight teeth with one radial face each. Write 0 to 7 clockwise beside the teeth. With zero on the left, mark its position on the base and read every count there. An adult cuts out the wheel and pierces the centre.
2. Fix the wheel with the pin so it turns freely, with the pin loose and its ends taped. Tape a 4 × 0.8 cm strip with its tip against a radial face. The wheel should turn one way only.
3. Cut an L-shaped lever from the card: a 9.7 × 1 cm arm and a 3.2 × 1 cm arm with a wedge at its end. Tape a toothpick along the long arm with its point 0.3 cm beyond the tip, pointing at a tooth. Tape the right end of the lever to the card so the arm can swing.
4. Push the wedge with a finger until the wheel clicks and draw a line along its tip. Stand a car at the line and lay the ruler on the car's other side. Turn the wheel to 0 by lifting the strip. Predict, then send four short cars along the ruler without pushing the wedge by hand and read the number. Reset, repeat with four long cars and finish with four short cars again.

The repeat shows how much two runs of the same setting differ. If the wheel skips or sticks, check that the toothpick rests against a face and that the strip clicks over each tooth.

**Why it moves.** The side of the car pushes the wedge sideways. The lever turns this push into a push of the toothpick on one tooth face, and the strip stops the wheel from slipping back. A ratchet and pawl work the same way: the pawl pushes the wheel one way and slides over the teeth on its return. The card describes this cause and leaves the result open. That a long car adds one tooth, like a short one, is a prediction to test. It needs a physical trial.

**Sources.** Henry T. Brown, *Five Hundred and Seven Mechanical Movements* (1868), and Neil Sclater, *Mechanisms and Mechanical Devices Sourcebook*, describe ratchet movements. The lever, the wedge and the self-marked lane are this lab's own design. No URL is cited because none was fetched and matched.

**Safety.** An adult cuts the wheel and opens the pin; tape its ends flat. Keep the toothpick pointing down and away from faces. Keep the pin, toothpick and car wheels away from children under three. Run the cars on a table or floor with nobody sitting in their path.

**Estimated budget.** Allow about CZK 10 for a pin, a toothpick and tape. Reuse a box for the card and borrow the cars, ruler and scissors. This is a planning estimate with no purchases or price survey.

## 📐 Geometry

The [model](scripts/traffic_counter.py) reads [centimetres](dimensions.yaml). Running `make model traffic-counter` measured the following. The values describe static fit in plan view.

| Quantity             | Value                                                                             |
| -------------------- | --------------------------------------------------------------------------------- |
| Wheel                | Ø 6 cm with root Ø 4.8 cm, eight teeth, 3 mm thick                                |
| Toothpick line       | 2.45 cm from the wheel centre, reaching 2.89 cm from it at the ends of the stroke |
| Travel for one tooth | 2.03 cm along that line                                                           |
| Pawl stroke          | 2.70 cm, allowed 2.28 to 2.90 cm                                                  |
| Lever swing          | 17.4 degrees in total about the tape hinge                                        |
| Toothpick at rest    | 0.25 cm before the first radial face                                              |
| Wedge push           | 1.51 cm, allowed 1.27 to 1.62 cm                                                  |
| Lane                 | 3.00 cm wide, wheel to car 1.68 cm                                                |
| Bore                 | 0.023 cm radial clearance around the pin                                          |
| Holding strip        | tip at (-2.83, 4.43) cm, end at (1.12, 5.08) cm on the 20 × 13 cm card            |

The lower limit is the travel for one tooth plus a 0.25 cm margin so the toothpick catches the next face. The upper limit keeps the toothpick on the faces along the whole stroke, so one pass cannot move two teeth. The allowed wedge push turns these limits into a window of 0.35 cm. A car 3 cm wide fits it within 0.11 cm either way. The child sets the lane from the pushed wedge: the line drawn along the tip of the wedge, with the ruler against the car, makes the car push by the same amount. The model treats the lever as rigid and the hinge as a pivot. Card flex, the grip of the holding strip, friction at the pin, the car's speed and completion by a child need a physical trial. No motion simulation or family results are recorded.

## 📝 Trial notes

No physical trial has been recorded. Open questions for the trial are whether the sprung toothpick lifts over the tooth tip on the return, whether the holding strip alone keeps the wheel on its tooth and whether a car with a gap of 2 cm lets the lever return between two cars.

## 🔬 Checked science

- A ratchet is a device that lets a wheel turn only one way.[^1]
- The pawl slides over the teeth in one direction and blocks the wheel in the other, like the holding strip on the card.[^2]
- A wedge forces two objects apart or pushes one away from a nearby surface, like the wedge the car's side pushes.[^3] The source treats a wedge as a thin inclined object; the card wedge is a simplified shape.
- A turnstile counts people the same way: unable to verify in the allowed source kinds after two attempts, so the card example is listed for the family.
- Pins, toothpicks and car wheels are small parts that children under three can choke on.[^4]

## 📝 Changelog

- **v3.0** — Add the printable *Counter wheel and lever* sheet and revise the illustrated instructions.
- **v2.0** — Add family play and discovery tasks to *Traffic counter* and revise the trial instructions.
- **v1.2** — Specify wheel, lever, strip and wedge dimensions and show how the counting mechanism fits.
- **v1.1** — Show digits on the rendered wheel and list the paper circle and numbering in both languages.
- **v1.0** — Introduce *Traffic counter* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^1]: Mechanisms and machines slides (inclined plane, ratchet), NPTEL course 112103109. <https://archive.nptel.ac.in/content/storage2/courses/112103109/chap2/slides/lec3_slides/slide12.htm>. "A ratchet is a device that allows a wheel to turn in only one direction." Fetched 2026-12-15.

[^2]: Mechanisms and machines slides (inclined plane, ratchet), NPTEL course 112103109. <https://archive.nptel.ac.in/content/storage2/courses/112103109/chap2/slides/lec3_slides/slide12.htm>. "The pawl slides over the teeth of the ratchet in one direction, but blocks the motion of the teeth." Fetched 2026-12-15.

[^3]: 6.3: Wedges, Mechanics Map, Engineering LibreTexts. <https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Mechanics_Map_(Moore_et_al.)/06:_Friction_and_Friction_Applications/6.03:_Wedges>. "A wedge is a thin, inclined-plane-shaped object that is used to force two objects apart." Fetched 2026-12-15.

[^4]: Child Safety: Summary Information for Small Parts, 16 C.F.R. Part 1501, U.S. Consumer Product Safety Commission. <https://www.cpsc.gov/s3fs-public/Small-Parts-16-C-F-R-Part-1501-English.pdf>. "This regulation prevents deaths and injuries to children under three from choking on, inhaling, or swallowing small objects." Fetched 2026-12-15.
