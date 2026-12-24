"""Trial: draw building steps, the small walkthrough and an animation from one description of a lab.

Usage: storyboard.py <file.yaml> ...   Writes the pictures to .temp/storyboard/. Changes no lab.

A step changes the state of named parts. Everything a step does not change stays, so a part cannot vanish.
A hand is a verb on a part. The program picks the pose, the contact, the side of the arm and the arrow.
A measured length is computed from the parts, so a number cannot disagree with the picture.
"""

import math
import sys
from pathlib import Path

import artwork
import yaml
from drawing import PANEL, TEAL, arrow, dim, group, path, rect, step, svg, sym

OUT = artwork.ROOT / ".temp/storyboard"

COLORS = {  # front, top, side, outline
    "wood": ("#D99035", "#FFD47E", "#B27532", "#8F4A26"),
    "blue": ("#3C9CDB", "#89D5F6", "#2267A0", "#1F4E86"),
    "red": ("#F2C18A", "#F36542", "#BD3926", "#9C2F22"),
    "tape": ("#F5E28A", "#FFF3B0", "#E0C964", "#8A5A12"),
    "metal": ("#A9BBC6", "#DDE6EA", "#8CA0AD", "#4A6273"),
    "ice": ("#BFE3F5", "#E8F6FC", "#8FC7E4", "#1F4E86"),
}
VERBS = {  # pose, scale, face, turned over when the arm comes from the left
    "press": ("hands/press", 0.9, "top"),
    "touch": ("hands/palm", 0.9, "top"),
    "pinch": ("hands/pinch", 0.8, "side"),
    "place": ("hands/span", 0.9, "top"),
    "shift": ("hands/span", 0.8, "top"),
    "slide": ("hands/push", 0.8, "behind"),
}


KEYS = {"shape", "size", "color", "rests", "wraps", "ticks", "mark", "tag"}


class Scene:
    """Hold the parts and the state after each step."""

    def __init__(self, source):
        data = yaml.safe_load(source.read_text(encoding="utf-8"))
        self.lab, self.steps, self.panels = data["lab"], data["steps"], data["panels"]
        sizes = yaml.safe_load((artwork.LABS / self.lab / "dimensions.yaml").read_text(encoding="utf-8"))
        self.parts = data["parts"]
        for name, part in self.parts.items():
            if set(part) - KEYS:
                raise ValueError(f"{name}: unknown key {set(part) - KEYS}")
            part["size"] = [float(sizes[v[1:]]) if isinstance(v, str) else float(v) for v in part["size"]]
        self.states, state = [], {}
        for entry in self.steps:
            state = {name: dict(value) for name, value in state.items()}
            for name, spot in entry.get("add", {}).items():
                state[name] = {"at": spot, "tilt": 0}
            for name, spot in entry.get("move", {}).items():
                state[name]["at"] = spot  # A part that was never added raises KeyError here.
            for name, angle in entry.get("tilt", {}).items():
                state[name]["tilt"] = angle
            self.states.append(state)
        self.check()

    def check(self):
        """Reject a part whose support is missing or that hangs over its edge by more than half."""
        for entry, state in zip(self.steps, self.states, strict=True):
            for name, value in state.items():
                base = self.parts[name].get("rests")
                if base and base not in state:
                    raise ValueError(f"{entry['id']}: {name} rests on {base}, which is not there")
                if base and self.parts[base]["size"][0] > 1 and abs(value["at"][0]) > self.parts[base]["size"][0] / 2:
                    raise ValueError(f"{entry['id']}: {name} would fall off {base}")

    def point(self, state, name, x, y, z):
        """Turn a point of a part, measured from the middle of its base, into world centimetres."""
        part, value = self.parts[name], state[name]
        x, y = x + value["at"][0], y + value["at"][1]
        a = math.radians(value["tilt"])
        x, z = x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)
        base = part.get("rests") or part.get("wraps")
        if not base:
            return x, y, z
        if part.get("wraps"):
            return x, y, z + (self.parts[base]["size"][2] if abs(x - value["at"][0]) < 0.6 else 0)
        return self.point(state, base, x, y, z + self.parts[base]["size"][2])


def project(p):
    """Show x to the right, y obliquely away and z up."""
    return p[0] + 0.3 * p[1], -0.45 * p[1] - 0.9 * p[2]


def faces(scene, state, name):
    """List the visible outlines of a part as (points, fill, outline width)."""
    part = scene.parts[name]
    w, d, h = (v / 2 for v in part["size"])
    h *= 2
    front, top, side, line = COLORS[part["color"]]

    def flat(*corners):
        return [project(scene.point(state, name, *c)) for c in corners]

    if part.get("wraps"):
        run = [(-w, 0), (-0.5, 0), (-0.4, 0), (0.4, 0), (0.5, 0), (w, 0)]
        return [(flat(*[(x, -d, z) for x, z in run], *[(x, d, z) for x, z in run[::-1]]), top, line, 1)]
    if part["shape"] == "bar":
        ring = [(-w, h / 2), (-w / 2, h), (w / 2, h), (w, h / 2), (w / 2, 0), (-w / 2, 0)]
        long = [ring[0], ring[1], ring[2], ring[3]]
        body = flat(*[(x, -d, z) for x, z in long], *[(x, d, z) for x, z in long[::-1]])
        shade = flat((w, -d, h / 2), (w, d, h / 2), (w / 2, d, h), (w / 2, -d, h))
        return [
            (body, top, line, 1),
            (shade, side, line, 0.6),
            (flat(*[(x, -d, z) for x, z in ring]), front, line, 0.9),
        ]
    out = [
        (flat((w, -d, 0), (w, d, 0), (w, d, h), (w, -d, h)), side, line, 1),
        (flat((-w, -d, h), (w, -d, h), (w, d, h), (-w, d, h)), top, line, 1),
        (flat((-w, -d, 0), (w, -d, 0), (w, -d, h), (-w, -d, h)), front, line, 1),
    ]
    if part.get("tag"):
        out.append((flat((-w, -d, 0), (w, -d, 0), (w, -d, h / 2), (-w, -d, h / 2)), "#FFF3B0", "#8A5A12", 0.8))
        out.append((flat((0, -d, 0), (0, -d, h / 2)), "none", "#BC3B25", 1.3))
    if part.get("mark"):
        out.append((flat((0, -d, h), (0, d, h)), "none", "#BC3B25", 1.3))
    if part.get("ticks"):
        count = int(w)
        out += [
            (flat((x, -d, h), (x, -d + (0.85 if x % 5 == 0 else 0.55), h)), "none", line, 0.7)
            for x in range(-count, count + 1)
        ]
    return out


def contact(scene, state, act, way):
    """Return where the hand touches: the top, the side, or the side behind the movement."""
    w, d, h = scene.parts[act["part"]]["size"]
    face = VERBS[act["verb"]][2]
    x = {"top": 0, "side": w / 2 * (1 if act.get("side", "right") == "right" else -1), "behind": -w / 2 * way}[face]
    y, z = (-d / 2, h / 2) if face == "behind" else (0, h)
    return project(scene.point(state, act["part"], x, y, z))


class Frame:
    """Fit one step into a picture and collect its marks."""

    def __init__(self, scene, number, box, scale=1.0):
        self.scene, self.number, self.box, self.size = scene, number, box, scale
        self.entry, self.state = scene.steps[number], scene.states[number]
        self.before = scene.states[number - 1] if number else {}
        points = [p for state in scene.states for name in state for face in faces(scene, state, name) for p in face[0]]
        left, right = min(p[0] for p in points), max(p[0] for p in points)
        top, bottom = min(p[1] for p in points), max(p[1] for p in points)
        x, y, w, h = box
        self.s = min((w - 24 * scale) / (right - left), (h - 58 * scale) / (bottom - top))
        self.o = (x + w / 2 - self.s * (left + right) / 2, y + h - 10 * scale - self.s * bottom)

    def put(self, p):
        """Turn projected centimetres into picture units."""
        return self.o[0] + self.s * p[0], self.o[1] + self.s * p[1]

    def d(self, points, closed=True):
        """Return path data of an outline."""
        return "M" + "L".join("{:.1f} {:.1f}".format(*self.put(p)) for p in points) + ("Z" if closed else "")

    def solid(self):
        """Draw every part.

        A part that slides is shown where it starts.
        """
        self.shown = (
            self.before
            if self.entry.get("act", {}).get("verb") in ("slide", "shift", "pinch") and self.entry.get("move")
            else self.state
        )
        out = []
        for name in self.shown:
            rows = [
                path(self.d(p, fill != "none"), line, 2.2 * k * self.size, fill)
                for p, fill, line, k in faces(self.scene, self.shown, name)
            ]
            out.append(group(rows, f' data-part="{name}"'))
        return out

    def way(self):
        """Return the direction of the moved part along x."""
        for name, spot in self.entry.get("move", {}).items():
            return 1 if spot[0] >= self.before[name]["at"][0] else -1
        return 1

    def marks(self):
        """Draw the hand, the arrow, the lengths and the symbols of a step."""
        out, act = [], self.entry.get("act")
        for first, second in self.entry.get("measure", []):
            out.append(self.length(first, second))
        if act:
            pose, size, _ = VERBS[act["verb"]]
            flip = (self.way() > 0) if act["verb"] == "slide" else act.get("arm") == "left"
            for name in filter(
                None, (act["part"], act.get("also"))
            ):  # The same hand on a second part, for a fair pair.
                x, y = self.put(contact(self.scene, self.shown, {**act, "part": name}, self.way()))
                out.append(sym(pose, x, y, size * self.size, 0, flip))
        if act and self.entry.get("move"):
            name = act["part"]
            w, _, h = self.scene.parts[name]["size"]
            a, b = (
                self.put(project(self.scene.point(s, name, self.way() * w / 2 if w < 9 else 0, 0, h)))
                for s in (self.before, self.state)
            )
            length = max(34 * self.size, abs(b[0] - a[0]))
            start = a[0] + self.way() * 8 * self.size - (self.s * w / 4 if w > 9 else 0)
            up = a[1] - (30 * self.size if w > 9 else 0)
            out.append(arrow(start, up, start + self.way() * length, up, TEAL, 5 * self.size, 11 * self.size))
        x, y, w, _ = self.box
        notes = [*self.entry.get("note", []), *(["actions/adult"] if act and act.get("who") == "adult" else [])]
        out += [
            sym(name, x + w - (24 + 38 * i) * self.size, y + 22 * self.size, 0.62 * self.size)
            for i, name in enumerate(notes)
        ]
        return out

    def length(self, first, second):
        """Draw a length between two parts on the same support.

        The number comes from the geometry.
        """
        a, b = sorted((first, second), key=lambda n: self.state[n]["at"][0])
        value = abs(self.state[a]["at"][0] - self.state[b]["at"][0])
        highest = (
            min(self.put(p)[1] for name in self.state for face in faces(self.scene, self.state, name) for p in face[0])
            - 9 * self.size
        )
        (x1, _), (x2, _) = (self.put(project(self.scene.point(self.state, n, 0, 0, 0))) for n in (a, b))
        near = self.state[a]["at"][0] < 0
        return dim(
            x1,
            highest,
            x2,
            highest,
            f"{value:g} cm",
            x1 - 4 if near else x2 + 4,
            highest - 12 * self.size,
            25 * self.size,
            "end" if near else "start",
        )


def write(name, w, h, title, lines):
    """Write one picture."""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(svg(w, h, title, lines), encoding="utf-8")


def animated(scene, move=1.2, hold=1.3):
    """Join the states into one drawing whose outlines glide from step to step."""
    frame = Frame(scene, len(scene.steps) - 1, (0, 0, 400, 220))
    total = len(scene.steps) * (move + hold)
    keys = [0.0] + [
        t / total for i in range(len(scene.steps)) for t in (i * (move + hold) + move, (i + 1) * (move + hold))
    ]
    timing = f'dur="{total:g}s" repeatCount="indefinite" keyTimes="{";".join(f"{k:.4f}" for k in keys)}"'

    def track(name, attribute, values, kind="animate", extra=""):
        first, rows = values[0], [values[0]] + [v for v in values[1:] for _ in (0, 1)]
        return f'<{kind} attributeName="{attribute}" {extra} {timing} values="{";".join(rows)}"/>' if first else ""

    out = [rect(0, 0, 400, 220, PANEL, 10, None)]
    for name in scene.states[-1]:
        born = next(i for i, s in enumerate(scene.states) if name in s)
        first = {k: dict(v) for k, v in scene.states[born].items()}
        rows = [first] * (born + 1) + scene.states[born:]
        outlines = [faces(scene, state, name) for state in rows]
        lines = []
        for k, (points, fill, line, width) in enumerate(outlines[-1]):
            values = [frame.d(o[k][0], fill != "none") for o in outlines]
            body = path(values[-1], line, 2.2 * width, fill)
            lines.append(body.replace("/>", ">") + track(name, "d", values) + "</path>")
        seen = ["0"] * (born + 1) + ["1"] * (len(scene.steps) - born)
        lines.append(track(name, "opacity", seen))
        out.append(group(lines, f' data-part="{name}"'))
    for i, entry in enumerate(scene.steps):
        if not entry.get("act"):
            continue
        act, single = entry["act"], Frame(scene, i, (0, 0, 400, 220))
        pose, size, _ = VERBS[act["verb"]]
        flip = (single.way() > 0) if act["verb"] == "slide" else act.get("arm") == "left"
        spots = []
        for j in range(len(scene.steps) + 1):
            state = scene.states[i - 1] if j <= i and i and act["part"] in scene.states[i - 1] else scene.states[i]
            spots.append("{:.1f} {:.1f}".format(*frame.put(contact(scene, state, act, single.way()))))
        seen = ["1" if j == i + 1 else "0" for j in range(len(scene.steps) + 1)]
        hand = sym(pose, 0, 0, size, 0, flip)
        out.append(
            group(
                [
                    hand,
                    track("hand", "transform", spots, "animateTransform", 'type="translate"'),
                    track("hand", "opacity", seen),
                ],
                ' opacity="0"',
            )
        )
    write(f"{scene.lab}-animated", 400, 220, "Building steps", out)


def draw(source):
    """Write every output of one description."""
    scene = Scene(source)
    for i, entry in enumerate(scene.steps):
        frame = Frame(scene, i, (0, 0, 400, 220))
        write(
            f"{scene.lab}-{entry['id']}",
            400,
            220,
            entry["id"],
            [rect(0, 0, 400, 220, PANEL, 10, None), *frame.solid(), *frame.marks()],
        )
    out, order = [], [entry["id"] for entry in scene.steps]
    for i, name in enumerate(scene.panels):
        x, y = 204 * (i % 2), 144 * (i // 2)
        frame = Frame(scene, order.index(name), (x, y, 196, 136), 0.62)
        out += [rect(x, y, 196, 136, PANEL, 10, None), *frame.solid(), *frame.marks(), step(i + 1, x + 21, y + 21)]
    write(f"{scene.lab}-walkthrough", 400, 280, "Steps", out)
    animated(scene)
    print(scene.lab, len(scene.steps), "steps from", source.stat().st_size, "bytes")


if __name__ == "__main__":
    for name in sys.argv[1:]:
        draw(Path(name))
