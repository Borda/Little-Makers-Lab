# ✋ Make the shared hands again

The shared hands in `content/guide/hands/` and the scissors in `content/guide/actions/cut.svg` come from these scripts. Use them to add a pose. The accepted shapes stay as they are.

- `poses.py` bends the joints, turns the view and names the contact point of each pose.
- `trace_hand.py` poses the model in Blender and traces it as an SVG.
- `remake.py` runs Blender, adds the scissors and the turned hand on an edge and compares the result with the shared symbols.

## 📥 Get the model

The model is the base mesh of the [MakeHuman project](https://github.com/makehumancommunity/makehuman/blob/master/LICENSE.md), released under CC0 1.0. It stays outside Git because of its size. Download three files at the revision that the hands were checked against.

```bash
mkdir -p .references/hands/makehuman && cd .references/hands/makehuman
for file in 3dobjs/base.obj rigs/default.mhskel rigs/default_weights.mhw; do
  curl -fLO "https://raw.githubusercontent.com/makehumancommunity/makehuman/a8bc2d54ff0ac92e78ff71431b1023eda42bf482/makehuman/data/$file"
done
```

## 🖐️ Add or check a pose

Run the comparison from the repository root. It takes about half a minute and prints `same` for each symbol that did not change.

```bash
.venv/bin/python tools/hands/remake.py .references/hands/makehuman
```

1. Add the pose to `poses.py`. Copy the closest one and change its joint angles.
2. Run `remake.py` with the model folder and the name of the pose. It prints `changed` because the symbol is new.
3. Add `--write` to save the symbol. Look at it with `.venv/bin/python tools/look.py hands`.
4. Compare it with the [rules for hands](../../docs/brand/README.md#shared-hands-tools-and-numbers), place it on a real thing and look at it at print size.

Another Blender version may move a line by a tenth of a unit. Look at the picture before you save such a change.
