# 🁫 Chain reaction machine

Tip one domino and see whether the last one sets a light toy car rolling. Compare 2, 3 and 6 cm gaps between the same six upright dominoes. Keep the floor, alignment, starting nudge and car fixed. Reset the rear of the car 1 cm from the last domino and put the tape marker alongside the same wheel each time. Predict and record whether that wheel moves forward.

## 🧪 Family trial

Use a smooth, level indoor floor away from foot traffic. Use a lightweight car with freely turning wheels and six matching dominoes, about 5 cm tall, or matching flat wooden blocks. Collect every piece after the trial. Keep pieces away from children under three. Reused toys and tools cost nothing if available. Allow up to CZK 10 for tape and a pencil already in use, or borrow the toys if needed. These are supply estimates.

The [Exploratorium’s Domino Effect](https://www.exploratorium.edu/sites/default/files/dominoeffect.pdf) shows how a tap propagates as a sequence of falls. Its [Chain Reaction guide](https://www.exploratorium.edu/sites/default/files/tinkering/files/Instructions/chainreaction_guide_final_-_screen.pdf) uses falling dominoes to pass a trigger between stages. In this activity the car is the visible output. The [CPSC’s toy guidance](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Toys) supports keeping possible choking hazards away from children under three.

## 📐 Model

The [geometry](dimensions.yaml) uses tiles 5 cm tall, 2.5 cm wide and 0.8 cm thick. The [model](scripts/domino_chain.py) compares the three measured face-to-face gaps and checks each setup against the reach of a falling tile rotating about its front bottom edge. It checks the fixed car clearance and measures wheel contact with the floor. The checked gaps are 2, 3 and 6 cm. In the front-edge pivot model the first two gaps allow contact above the middle of the next tile and a 6 cm gap is wider than the 5.06 cm maximum reach. The low car body sits 1 cm beyond the last tile, and all four tyres contact the floor. The opening shows the 3 cm setup.

> [!NOTE]
> Check whether the car actually rolls with the supplied pieces. The model establishes static placement and theoretical reach. A physical family trial is pending.

## 📝 Changelog

- **v1.0** — Reuse shared 3D helpers for bounding-box measurements after modifiers.
- **v1.0** — Introduce *Chain reaction machine* with Czech and English instructions, printable illustrations and a 3D assembly model.
