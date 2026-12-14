# 🥄 Conductivity tester

Compare a plain metal spoon, an uncoated rigid plastic spoon and the open gap. Ask the child to predict light or dark before each trial. Keep the source, bulb and leads fixed. The empty gap is a check on the setup and the metal spoon provides a reference. A dark lamp alone cannot distinguish a poor connection from a material that passes too little current to light it.

## 🧪 Family trial

On a dry indoor table, draw A–C and trace from plus through the lamp. The paper test finds the gap and identifies where material matters. Use a protected classroom kit for any live observation. The adult keeps the 1.5 V incandescent lamp in series at all times, fits one intact 1.5 V AA as the kit recommends, and operates the leads throughout. Use a kit with a fused holder, fitted insulated clips and matching rated parts. Never bridge the holder poles or use mains. Clip to two separated points on a clean dry handle. Remove the cell before swapping samples and keep it out of children's reach. Stop for heating or damage. If metal stays dark, check the unpowered kit and clean contacts before comparing materials. Keep paper results and live observations separate.

Allow about 20 minutes. Reuse spoons, paper and a pencil and borrow the circuit set. A compatible cell already on hand keeps the material cost at CZK 0. An optional replacement at about CZK 20 is a planning estimate. No new purchase is required.

## 📐 Model

The [assembly](scripts/conductivity_tester.py) uses the [dimensions](dimensions.yaml) in centimetres. The spoon handle measures 1.25 cm across and the two flat contact pads are 5.50 cm apart. The checked tray fits a 5.00 × 1.44 cm representative AA. The open gap clears both pads. The saved model shows the metal reference. The plastic trial uses the same representative test envelope. The geometry establishes fit only. Electrical performance, print and family trials are pending.

## 📚 Sources

- [New Zealand Curriculum conductivity activity](https://newzealandcurriculum.tahurangi.education.govt.nz/teaching-activity-conducting-electricity/5637152076.p) uses a lamp, battery holder and interruption for testing sample materials. The spoons and open reference here make the three comparisons at one pair of contacts.
- [California Department of Education electrical safety](https://www.cde.ca.gov/ci/pl/electricalsafety.asp) identifies short circuits, heat and damaged insulation as risks. It calls for dry surfaces, classroom-rated equipment and disconnected power during adjustments. [Energizer E91 datasheet](https://data.energizer.com/pdfs/E91_Max_EU.pdf) supplies representative AA dimensions.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for rounded electrical contacts, insulated leads and single-axis mesh measurements.
- **v1.0** — Introduce *Conductivity tester* with Czech and English instructions, printable illustrations and a 3D assembly model.
