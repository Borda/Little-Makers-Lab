# 🖐️ Mirror Hands

How closely can you match the heights of your index fingertips with your eyes shut? The hands stay in position together while a partner reads the ruler. [Depth Perception](../depth-perception/README.md) compares one eye with two when guiding straws. Here the child tries matching the positions of their fingers without sight.

## 🧪 Family trial

Seat the child at a clear indoor table. Stand a 15 cm ruler upright in a small lump of modelling clay, with the scale facing the helper. Put one stable book beside it. With eyes closed, the child rests one index fingertip on the book at its inner edge and holds the other in the air opposite it. Use both index fingertips throughout. Neither fingertip touches the ruler or the other hand. Keep the fingertip pads in the plane of the ruler so the helper can read their heights from the side with minimal parallax. Measure at eye level to each pad. Record the larger reading minus the smaller in centimetres.

Lower both hands between attempts. Repeat with eyes open at the same stack height and write both results. Use the same arrangement for the two- and three-book trials. Keep the hands' roles and the observer the same. The observer keeps the readings quiet until each pair is complete. Compare within each pair because book height also changes. The oldest challenge can swap the hands while keeping the same books and ruler. Closed eyes always come first in the main activity, so practice or remembering the motion can influence the comparison. The helper keeps the stack low and stable and stops the activity if the child feels uncomfortable.

Reused books, ruler and pencil have no additional purchase cost. Budget estimate for one lump of clay and one print is CZK 5–20. A basic 15 cm ruler and pencil are estimated at CZK 25–70 together if needed.

## 📐 Geometry

The [model](scripts/mirrored_hands.py) used a stack of three 2.4 cm books and a 15 cm ruler. With one, two and three books, the evaluated meshes placed the supported pad at 2.40, 4.80 and 7.20 cm. At each height the model checked an exact match and a free fingertip 1.60 cm lower. Both pads were inside the readable range. The closest clearance from either finger to the ruler was 1.48 cm. The two-book offset setup appears in the render. The [measurement drawing](drawings/heights.svg) uses rounded example readings of 5 cm and 3 cm.

## 💡 Position sense

Signals from areas including the muscles and skin provide information about the positions of body parts even without vision. The simultaneous, two-hand comparison borrows the idea of two-limb position matching from research. The household version measures the height difference between fingertips and has touch cues at the supported fingertip. A static model checks whether the setup can be illustrated at the chosen dimensions. Actual matching results, practical measurement accuracy and child usability require family trials. [Review of proprioception](https://pubmed.ncbi.nlm.nih.gov/23073629/) · [Methods of measuring limb position](https://pubmed.ncbi.nlm.nih.gov/34482421/)

## 📝 Changelog

- **v1.0** — Introduce *Mirror Hands* with Czech and English instructions, printable illustrations and a 3D assembly model.
