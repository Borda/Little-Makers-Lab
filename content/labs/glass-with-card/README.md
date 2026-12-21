# 💧 Glass with a card

The child predicts whether a card will stay across an inverted plastic tumbler when an adult releases it. The comparison changes whether air can enter through a hole at the upper end. [Dry tissue under water](../dry-tissue/README.md) traps an air pocket under water. Here a pressure difference across the card is the question.

## 🧪 Family trial

Use one rigid clear plastic tumbler with a smooth circular rim no wider than 8 cm. Prepare a flat, smooth 10 × 10 cm card from a stiff plastic food-box lid. At a dry workbench, the adult wears eye protection and secures the empty cup before drilling a 3 mm hole in the middle of its base. Smooth the edge, remove the swarf and inspect for cracks. Have the adult keep control of the cup and card at the sink. Stop and wipe up spills.

With the hole closed by the adult's finger, fill the cup to its rim. Lay the card flat across the entire rim. The adult keeps one hand pressing the card to the rim and the hole closed with the other while turning the cup upside down over the empty sink. The child says “now” after two seconds. The adult releases the card and the child counts up to five seconds. Score an immediate drop as zero seconds and a card still in place after five seconds as at least five seconds. Hold the card in place again before turning the cup upright. Repeat with the same fill, wait and release, this time lifting the finger from the hole when releasing the card. Repeat the closed trial to check the baseline.

Before scoring, confirm that the wet, uncovered vent passes air or freely passes a trickle of water at the tap. If water leaks before release, reset and check the rim and vent. If the covered control still falls immediately, the setup cannot compare the states yet. A friend can guess and have a turn calling the release.

Planning estimate of CZK 0–30 for water and reused plastic. The drill, bit, clamp and safety glasses are adult tools. Availability and the suitability of the exact cup remain to be confirmed with the family.

## 📐 Geometry

The [model](scripts/glass_with_card.py) checks the fitted cup, vent and card using [centimetres](dimensions.yaml). The 3 mm vent is centred within the plastic base. A 10 cm square card over an 8 cm rim leaves 1 cm on each side. Both parts fit over the model sink. The opening shows the assembly before turning. A wet seal, repeatable drop time and a child's ability to follow the sequence require a physical trial.

## 🔬 Checked science

- In the sealed inverted setup, outside air pushes up on the card. When the upper vent is opened, outside pressure reaches the inside of the cup and the water pushes the card down.[^1]
- Outside air pressure holds a suction cup against a smooth surface when the pressure under it is lower.[^2]
- The adult needs eye protection and a secured workpiece for drilling.[^3]

## 📝 Changelog

- **v2.1** — Clarify the adult handoff for covering the hole and inverting the cup.
- **v2.0** — Add family play and discovery tasks to *Glass with a card* and revise the trial heading.
- **v1.0** — Introduce *Glass with a card* as a Czech and English activity card with illustrations, a checked 3D model.

[^1]: The card that defies gravity, University of Delaware. <https://www.eecis.udel.edu/~vijay/BLAST/air_pressure/card_air_pressure.html>. "cancel each other out and the weight of the water will push the card down." Fetched 2026-12-20.

[^2]: Chapter 15, University of California, Irvine. <https://webapps.ps.uci.edu/~cyu/p3B/LectureNotes/Lectures_on_Chapter15/chapter15_html/>. "The atmospheric pressure outside the cup is much stronger, so it pushes the cup against the flat surface." Fetched 2026-12-20.

[^3]: Powered Hand Tools – Drills, Canadian Centre for Occupational Health and Safety. <https://www.ccohs.ca/oshanswers/safety_haz/power_tools/drills.html?wbdisable=true>. "Clamp small stock securely to prevent twisting or spinning." Fetched 2026-12-20.
