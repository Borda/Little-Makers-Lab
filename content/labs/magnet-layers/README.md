# 🧲 Magnet and clip

Can a magnet lift a steel paper clip through two layers of thin card? This chapter 17 comparison deliberately starts with direct contact. The chapter’s magnetic maze steers an object. This experiment measures the lift threshold as spacing changes.

## 🧪 Family trial

Use one ordinary fully enclosed fridge magnet, a single 5 cm steel paper clip and two 8 × 4 cm strips cut from the same flat carton. Work indoors on a wooden table. Hold the card by its ends and keep it level so the magnet stays centred. Never pinch the clip with the card. The clip stays free to fall. Hold both strips together at the ends in the stacked trial.

1. Predict yes or no for zero, one and two strips. Place the same face of the magnet above the centre of the clip each time.
2. Lift slowly and score yes only if the entire clip clears the table for two seconds. Reset it flat before each trial. Compare the highest successful layer count with the prediction.
3. If direct contact fails, check whether this clip is attracted to this magnet before interpreting the other results. If every trial works, report at least two layers. Try a third identical strip from the carton as an extension.

The [University of Kentucky distance activity](https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm) explains why orientation matters and the pull weakens with distance. Here equal layers set the spacing and a timed lift gives a visible outcome. [Vanderbilt University’s Floating Paperclip Lab](https://cdn.vanderbilt.edu/vu-URL/wp-content/uploads/sites/336/2020/11/19175528/Floating-_Paperclip_Kit.pdf#page=2) tests cardboard and other materials in a fixed gap between a magnet and a paper clip. The card acts as a spacer. This test gives a result for one set of materials and does not measure force in newtons.

## 🧑 Safety and supplies

An adult supervises and checks the enclosure before use. Exclude small, loose or high-powered magnets. Keep all parts away from mouths, noses and younger children. Stop if the case is damaged or any part comes loose. Seek immediate medical care for suspected magnet ingestion, even without symptoms. See the [US Consumer Product Safety Commission warning](https://www.cpsc.gov/Newsroom/News-Releases/2021/Ingestion-of-High-Powered-Magnetic-Balls-and-Magnetic-Cubes-Poses-Serious-Risk-of-Severe-Internal-Injury-or-Death-in-Children-and-Teens).

The 20 minutes and ages 7–12 are estimates. Allow CZK 0 with a reused tea carton, existing stationery and a suitable household or borrowed magnet. No purchases or prices have been verified.

## 📐 Geometry

The [model](scripts/magnet_layers.py) checked the [dimensions](dimensions.yaml) with Blender. The clip measures 5 × 1.4 cm and the wire diameter is 0.12 cm. Each centred 8 × 4 cm strip extends 2 cm beyond the 4 cm magnet on either side for fingers. With a model thickness of 0.1 cm per strip, the measured gaps from wire to case at contact were 0, 0.1 and 0.2 cm. Real carton thickness varies.

The opening shows the one-strip setup approaching the clip with a 1.3 cm gap for visibility. The smaller side views exaggerate layer thickness. The geometry check measures only spacing. A family lift trial is still needed to find whether this set of layers produces both outcomes.

## 🔬 Checked science

- Adding equal card layers increases the distance from the magnet to the steel clip. Magnetic attraction weakens as separation increases.[^magnet-distance]
- The adult excludes small or powerful magnets, checks the case and seeks immediate medical help if a magnet may have been swallowed.[^magnet-safety]

## 📝 Changelog

- **v2.0** — Add family play and discovery tasks to *Magnet and clip* and revise the trial instructions.
- **v1.1** — Keep the same magnet face down and check each lift from the side after two seconds.
- **v1.0** — Introduce *Magnet and clip* with Czech and English instructions, printable illustrations and a 3D assembly model.

[^magnet-distance]: Range of the Magnetic Force, University of Kentucky. <https://www.pa.uky.edu/sciworks/emmod/em/magnet2.htm>. "The magnetic force gets weaker with distance." Fetched 2026-12-20.

[^magnet-safety]: Ingestion of High-Powered Magnetic Balls and Magnetic Cubes Poses Serious Risk of Severe Internal Injury or Death in Children and Teens, US Consumer Product Safety Commission. <https://www.cpsc.gov/Newsroom/News-Releases/2021/Ingestion-of-High-Powered-Magnetic-Balls-and-Magnetic-Cubes-Poses-Serious-Risk-of-Severe-Internal-Injury-or-Death-in-Children-and-Teens>. "Seek immediate medical attention if you suspect your child may have swallowed a magnet." Fetched 2026-12-20.
