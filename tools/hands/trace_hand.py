"""Pose a real CC0 hand in Blender and trace it in the drawing style of the book.

`remake.py` runs this script: Blender --background --factory-startup --python trace_hand.py -- <model> <output> [pose ...]
"""

import json
import math
import sys
from itertools import pairwise
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

ARGS = sys.argv[sys.argv.index("--") + 1 :]
SRC, OUT = Path(ARGS[0]), Path(ARGS[1])
sys.path.insert(0, str(Path(__file__).parent))
from poses import poses

INK, SKIN, DEEP, LINE, NAIL = "#8F4A26", "#F2C09A", "#E6AB82", "#B8703F", "#FBE3D2"
N = 700  # pixels along the drawing box
FINGERS = {"thumb": 1, "index": 2, "middle": 3, "ring": 4, "little": 5}


def load():
    """Read the left forearm and hand with their joints and weights."""
    verts, faces, group = [], [], ""
    for line in (SRC / "base.obj").read_text().splitlines():
        if line.startswith("v "):
            verts.append(tuple(map(float, line.split()[1:4])))
        elif line.startswith("g "):
            group = line[2:].strip()
        elif line.startswith("f ") and group == "body":
            faces.append([int(p.split("/")[0]) - 1 for p in line.split()[1:]])
    rig = json.loads((SRC / "default.mhskel").read_text())
    weights = json.loads((SRC / "default_weights.mhw").read_text())["weights"]
    joint = {k: Vector(np.mean([verts[i] for i in v], axis=0)) for k, v in rig["joints"].items()}
    bones = {
        k: b
        for k, b in rig["bones"].items()
        if k.endswith(".L") and k.startswith(("lowerarm", "wrist", "metacarpal", "finger"))
    }
    near = {i for k in bones for i, w in weights[k] if w > 0.02}
    faces = [f for f in faces if all(i in near for i in f)]
    used = sorted({i for f in faces for i in f})
    new = {old: n for n, old in enumerate(used)}
    mesh = bpy.data.meshes.new("hand")
    mesh.from_pydata([verts[i] for i in used], [], [[new[i] for i in f] for f in faces])
    obj = bpy.data.objects.new("hand", mesh)
    bpy.context.collection.objects.link(obj)
    for k in bones:
        vg = obj.vertex_groups.new(name=k)
        for i, w in weights[k]:
            if i in new:
                vg.add([new[i]], w, "REPLACE")
    obj.modifiers.new("s", "SUBSURF").levels = 2
    dense = obj.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    names = [g.name for g in obj.vertex_groups]
    P = np.array([v.co[:] for v in dense.vertices])
    W = np.zeros((len(P), len(names)))
    for v in dense.vertices:
        for g in v.groups:
            W[v.index, g.group] = g.weight
    W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
    dense.calc_loop_triangles()
    T = np.array([t.vertices[:] for t in dense.loop_triangles])
    ends = {k: (joint[b["head"]], joint[b["tail"]], b["parent"]) for k, b in bones.items()}
    return P, W, T, names, ends


P0, W0, TRI, NAMES, ENDS = load()
WRIST = ENDS["wrist.L"][0]
KNUCKLE = {f: ENDS[f"finger{n}-1.L"][0] for f, n in FINGERS.items()}
# Hand frame: x runs to the fingertips, y from the little finger to the index finger, z out of the back of the hand.
X = (KNUCKLE["middle"] - WRIST).normalized()
Y = KNUCKLE["index"] - KNUCKLE["little"]
Y = (Y - X * Y.dot(X)).normalized()
Z = X.cross(Y)
# The thumb grows on the palm side, so it tells which way the back of the hand faces.
if (ENDS["finger1-3.L"][1] - WRIST).dot(Z) > 0 and (ENDS["finger3-3.L"][1] - KNUCKLE["middle"]).dot(Z) > 0:
    Z = -Z
H = Matrix((X, Y, Z))  # world to hand axes
SCALE = 1 / (ENDS["finger3-3.L"][1] - WRIST).length


def prepare():
    """Give the fingers a little more flesh and end the arm behind the wrist."""
    global P0
    tri = P0[TRI]
    fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    vn = np.zeros_like(P0)
    for i in range(3):
        np.add.at(vn, TRI[:, i], fn)
    vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-9)
    if ((P0 - P0.mean(0)) * vn).sum() < 0:
        vn = -vn
    own = W0[:, [i for i, k in enumerate(NAMES) if k.startswith("finger")]].sum(1)
    P0 = P0 + vn * own[:, None] * 0.017 / SCALE


prepare()


def turn(origin, axis, degrees):
    return Matrix.Translation(origin) @ Matrix.Rotation(math.radians(degrees), 4, axis) @ Matrix.Translation(-origin)


def pose(spec):
    """Bend each joint towards the palm.

    Give (knuckle, middle joint, end joint, spread) for every finger.
    """
    moves = bones(spec)
    M = np.array([moves[k] for k in NAMES])
    hom = np.c_[P0, np.ones(len(P0))]
    return np.einsum("vb,bij,vj->vi", W0, M, hom)[:, :3], moves


def bones(spec):
    """Turn each bone with the bones before it."""
    moves = {k: Matrix.Identity(4) for k in NAMES}
    bend = spec.get("wrist", (0, 0))
    hand = turn(WRIST, Y, -bend[0]) @ turn(WRIST, Z, bend[1])
    for k in NAMES:
        if not k.startswith("lowerarm"):
            moves[k] = hand.copy()
    for f, n in FINGERS.items():
        a = spec[f]
        m = hand.copy()
        for j in (1, 2, 3):
            head, tail, _ = ENDS[f"finger{n}-{j}.L"]
            d = (tail - head).normalized()
            if f == "thumb":
                # The thumb bends across the palm, so its hinge follows its own nail.
                hinge = d.cross((Z * 0.35 + Y * 0.94).normalized()).normalized()
                if j == 1:
                    m = m @ turn(head, X, a[3]) @ turn(head, Z, a[4])
            else:
                hinge = d.cross(Z).normalized()
                if j == 1:
                    m = m @ turn(head, Z, a[3])
            m = m @ turn(head, hinge, -a[j - 1])
            moves[f"finger{n}-{j}.L"] = m.copy()
    return moves


def pads(spec, moves=None):
    """Find the soft middle of each fingertip."""
    moves = moves or pose(spec)[1]
    out = {}
    for f, n in FINGERS.items():
        head, tail, _ = ENDS[f"finger{n}-3.L"]
        out[f] = moves[f"finger{n}-3.L"] @ (head + (tail - head) * 0.72)
    return out


def meet(spec, other, gap):
    """Turn the thumb until its pad rests on another finger."""
    rng = np.random.default_rng(1)
    start = np.array(spec["thumb"], float)
    low, high = np.array([-15, 0, -5, -60, -45]), np.array([45, 55, 45, 60, 60])

    def cost(t):
        trial = {**spec, "thumb": tuple(t)}
        p = pads(trial, bones(trial))
        reach = (p["thumb"] - p[other]).length * SCALE
        return abs(reach - gap) * 60 + 0.0006 * ((t - start) ** 2).sum()

    best, value, step = start, cost(start), 18.0
    for _ in range(1500):
        t = np.clip(best + rng.normal(0, step, 5), low, high)
        if (c := cost(t)) < value:
            best, value = t, c
        step = max(0.8, step * 0.997)
    print("thumb", best.round(0), "cost", round(value, 2))
    return {**spec, "thumb": tuple(best)}


def nail_mask(wraps=None):
    """Mark the nail of each finger on the unbent hand, so that it turns with the finger.

    A finger may carry its own width and lower edge, so that a sliver of the nail shows from the side.
    """
    nail = np.zeros(len(P0))
    for f, n in FINGERS.items():
        head, tail, _ = ENDS[f"finger{n}-3.L"]
        d = (tail - head).normalized()
        up = (Z * 0.35 + Y * 0.94).normalized() if f == "thumb" else Z
        up = (up - d * up.dot(d)).normalized()
        across = d.cross(up)
        rel = P0 - np.array(tail)
        size = (tail - head).length
        own = W0[:, NAMES.index(f"finger{n}-3.L")] > 0.5
        along, side, high = rel @ np.array(d), rel @ np.array(across), rel @ np.array(up)
        width = np.abs(side[own]).max()
        wrap, low = (wraps or {}).get(f, (0.68, 0.0))
        r = ((along + 0.2 * size) / (0.36 * size)) ** 2 + (side / (wrap * width)) ** 2
        nail = np.maximum(nail, np.where(own & (high > low * width), np.clip(2 - r, 0, 2), 0))
    return nail


NAILS = nail_mask()
ALONG = (P0 - np.array(WRIST)) @ np.array(X) * SCALE
OWNER = np.stack(
    [
        W0[:, [i for i, k in enumerate(NAMES) if k.startswith(f"finger{n}-") and (n > 1 or k[8] != "1")]].sum(1)
        for n in FINGERS.values()
    ],
    1,
)


def palm_creases(which):
    """Lay the creases of the palm and of the finger joints on the inside of the unbent hand."""
    flat = lambda p: ((p - WRIST).dot(X) * SCALE, (p - WRIST).dot(Y) * SCALE)
    k = {f: flat(KNUCKLE[f]) for f in FINGERS}
    yi, ym, yl = k["index"][1], k["middle"][1], k["little"][1]
    top = k["middle"][0]
    out = []
    if "palm" in which:
        out += [
            [
                (top - 0.12, yl - 0.05),
                (top - 0.085, yl + 0.02),
                (top - 0.06, ym - 0.04),
                (top - 0.01, (yi + ym) / 2 + 0.01),
            ],
            [(top - 0.13, yi + 0.05), (top - 0.15, ym + 0.02), (top - 0.2, (ym + yl) / 2), (top - 0.26, yl + 0.0)],
            [(top - 0.14, yi + 0.045), (top - 0.2, yi - 0.015), (top - 0.32, ym - 0.0), (top - 0.45, ym + 0.02)],
        ]
    for f in which:
        if f in FINGERS and f != "thumb":
            for j in (2, 3):
                x, y = flat(ENDS[f"finger{FINGERS[f]}-{j}.L"][0])
                out.append([(x, y - 0.024), (x - 0.006, y), (x, y + 0.024)])
    return out


def knuckle_marks(joints):
    """Lay a short arc over the back of the named finger joints of the unbent hand."""
    out = []
    for f, j in joints:
        head = ENDS[f"finger{FINGERS[f]}-{j}.L"][0] - WRIST
        x, y = head.dot(X) * SCALE, head.dot(Y) * SCALE
        out.append([(x, y - 0.02), (x + 0.009, y), (x, y + 0.02)])
    return out


def crease_lines(curves, xy, z, depth, px, back=False):
    """Move the creases with the bent hand and keep their visible parts."""
    rel = P0 - np.array(WRIST)
    plane = np.c_[rel @ np.array(X), rel @ np.array(Y)] * SCALE
    high = rel @ np.array(Z) * SCALE
    out = []
    if back:
        high = -high
    for curve in curves:
        c = np.array(curve)
        t = np.linspace(0, len(c) - 1, 40)
        i = np.minimum(t.astype(int), len(c) - 2)
        # Catmull-Rom through the given points.
        pad = np.vstack([2 * c[0] - c[1], c, 2 * c[-1] - c[-2]])
        u = (t - i)[:, None]
        a, b, d, e = pad[i], pad[i + 1], pad[i + 2], pad[i + 3]
        path = 0.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u**2 + (3 * b - a - 3 * d + e) * u**3)
        run = []
        for q in path:
            dist = np.hypot(*(plane - q).T)
            near = np.argsort(dist)[:60]
            near = near[high[near] < high[near].min() + 0.03][:8]
            w = 1 / (dist[near] + 0.004) ** 2
            w /= w.sum()
            at, deep = w @ xy[near], w @ z[near]
            ix, iy = int(at[0] / px), int(at[1] / px)
            if 0 <= ix < N and 0 <= iy < N and abs(depth[iy, ix] - deep) < 1.2:
                run.append(tuple(at))
        if len(run) > 15:
            Q = np.array(run)
            for _ in range(8):
                Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
            out.append([tuple(v) for v in Q])
    return out


def blur(a, r):
    k = np.exp(-0.5 * (np.arange(-3 * r, 3 * r + 1) / r) ** 2)
    k /= k.sum()
    for axis in (0, 1):
        a = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 3 * r, mode="edge"), k, "valid"), axis, a)
    return a


def march(a, level):
    """Trace closed curves around the area above one level."""
    a = np.pad(a, 1, constant_values=-1.0)
    segs = {}
    b = a > level
    ys, xs = np.where((b[:-1, :-1] ^ b[1:, 1:]) | (b[:-1, 1:] ^ b[1:, :-1]) | (b[:-1, :-1] ^ b[:-1, 1:]))

    def cross(p, q):
        t = (level - a[p]) / (a[q] - a[p])
        return (min(p, q), max(p, q)), (p[1] + (q[1] - p[1]) * t - 1, p[0] + (q[0] - p[0]) * t - 1)

    points = {}
    for y, x in zip(ys, xs):
        c = [(y, x), (y, x + 1), (y + 1, x + 1), (y + 1, x)]
        cut = []
        for i in range(4):
            p, q = c[i], c[(i + 1) % 4]
            if b[p] != b[q]:
                key, at = cross(p, q)
                points[key] = at
                cut.append((key, b[p]))
        for i in range(0, len(cut) - 1, 2):
            (k1, inside), (k2, _) = cut[i], cut[i + 1]
            s, e = (k1, k2) if inside else (k2, k1)
            segs[s] = e
    loops = []
    while segs:
        s, e = segs.popitem()
        loop = [s]
        while e in segs:
            loop.append(e)
            e = segs.pop(e)
        loops.append([points[k] for k in loop])
    return loops


def thin(points, tol, closed):
    """Keep the few points that carry the shape."""
    P = np.array(points)
    if closed:
        far = int(np.argmax(((P - P[0]) ** 2).sum(1)))
        a, b = thin(points[: far + 1], tol, False), thin(points[far:] + points[:1], tol, False)
        return a[:-1] + b[:-1]
    keep, stack = {0, len(P) - 1}, [(0, len(P) - 1)]
    while stack:
        i, j = stack.pop()
        if j - i < 2:
            continue
        d = P[j] - P[i]
        m = math.hypot(*d) or 1e-9
        q = P[i + 1 : j] - P[i]
        dist = np.abs(q[:, 0] * d[1] - q[:, 1] * d[0]) / m if m > 1e-6 else np.hypot(q[:, 0], q[:, 1])
        k = int(np.argmax(dist))
        if dist[k] > tol:
            keep.add(i + 1 + k)
            stack += [(i, i + 1 + k), (i + 1 + k, j)]
    return [tuple(P[i]) for i in sorted(keep)]


def smooth(points, closed):
    """Draw one soft curve through the points."""
    n = len(points)
    at = (lambda i: points[i % n]) if closed else (lambda i: points[max(0, min(n - 1, i))])
    g = lambda v: f"{round(v, 1):g}"
    d = f"M{g(points[0][0])} {g(points[0][1])}"
    for i in range(n if closed else n - 1):
        a, b, c, e = map(np.array, (at(i - 1), at(i), at(i + 1), at(i + 2)))
        l1, l0, l2 = (np.linalg.norm(c - b) or 1), (np.linalg.norm(b - a) or 1), (np.linalg.norm(e - c) or 1)
        t1 = (c - a) / (l0 + l1) * l1 / 3
        t2 = (e - b) / (l1 + l2) * l1 / 3
        d += "C" + " ".join(g(v) for v in (*(b + t1), *(c - t2), *c))
    return d + ("Z" if closed else "")


def draw(name, spec, title):
    if "meet" in spec:
        spec = meet(spec, *spec["meet"])
    V, _ = pose(spec)
    R = np.array(H.to_3x3()) if len(H) == 3 else np.array(H)
    V = (V - np.array(WRIST)) @ R.T * SCALE
    # Look at the hand along one direction, with "up" on the page.
    eye = Vector(spec["view"]).normalized()
    up = Vector(spec["up"])
    up = (up - eye * up.dot(eye)).normalized()
    right = up.cross(eye)
    C = np.array([right, up, eye])
    V = V @ C.T
    if spec.get("mirror"):
        V[:, 0] *= -1
    tri = V[TRI]
    fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    vn = np.zeros_like(V)
    for i in range(3):
        np.add.at(vn, TRI[:, i], fn)
    vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-9)
    s = spec["size"]
    xy = np.c_[V[:, 0] * s, -V[:, 1] * s]
    arm = np.array(spec["at"])
    tip = spec["touch"](V, xy)
    xy = xy - tip + arm
    # Hit the nearest surface at every pixel.
    tree = BVHTree.FromPolygons([Vector((x, y, z)) for (x, y), z in zip(xy, V[:, 2] * s)], TRI.tolist())
    px = 100 / N
    depth = np.full((N, N), -1e3)
    face = np.full((N, N), -1)
    bary = np.zeros((N, N, 3))
    down = Vector((0, 0, -1))
    lo, hi = np.maximum((xy.min(0) / px).astype(int) - 2, 0), np.minimum((xy.max(0) / px).astype(int) + 2, N)
    for iy in range(lo[1], hi[1]):
        for ix in range(lo[0], hi[0]):
            loc, _, fi, _ = tree.ray_cast(Vector(((ix + 0.5) * px, (iy + 0.5) * px, 900)), down)
            if fi is None:
                continue
            depth[iy, ix], face[iy, ix] = loc.z, fi
            a, b, c = (xy[i] for i in TRI[fi])
            q = np.array(loc[:2])
            den = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]) or 1e-12
            v = ((q[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (q[1] - a[1])) / den
            w = ((b[0] - a[0]) * (q[1] - a[1]) - (q[0] - a[0]) * (b[1] - a[1])) / den
            bary[iy, ix] = (1 - v - w, v, w)
    ids = TRI[np.maximum(face, 0)]
    at = lambda values: (
        np.einsum("yxk,yxk->yx", values[ids], bary)
        if values.ndim == 1
        else np.einsum("yxkc,yxk->yxc", values[ids], bary)
    )
    hit = (face >= 0) & (at(ALONG) > -spec.get("arm", 0.62))
    if "only" in spec:
        # Keep the part of the hand that lies in front of the held object.
        near = at(OWNER)
        hit &= np.isin(near.argmax(2), [list(FINGERS).index(f) for f in spec["only"]]) & (near.max(2) > 0.5)
    whole, back = hit.copy(), depth.copy()
    if "front" in spec:
        # Keep the thumb and whatever lies nearer to the viewer than the middle of the held thing.
        near = at(OWNER)
        lead = np.isin(near.argmax(2), [list(FINGERS).index(f) for f in spec.get("lead", ("thumb",))])
        thumb = lead & (near.max(2) > spec.get("thumb_share", 0.5))
        core = lead & (near.max(2) > 0.5)
        for f in spec.get("tips", ()):
            end = at(W0[:, NAMES.index(f"finger{FINGERS[f]}-3.L")]) > 0.5
            thumb, core = thumb | end, core | end
        hit &= (depth > spec["front"] * s) | core | (soften(thumb & hit, spec.get("round", 0.03)) > 0.5)
    depth = np.where(hit, depth, -1e3)
    normal = at(vn)
    front = 1 if normal[hit][:, 2].mean() > 0 else -1
    light = np.array(spec.get("light", (-0.55, 0.62, 0.56)))
    lit = np.where(hit, (normal * front) @ (light / np.linalg.norm(light)), 1.0)
    conv = lambda loop: [((x + 0.5) * px, (y + 0.5) * px) for x, y in loop]
    area = lambda q: abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))) / 2
    solid = blur(hit.astype(float), 4)
    outline = [q for q in map(conv, march(solid, 0.5)) if area(q) > 1.5]
    tidy = lambda loops, tol: "".join(smooth(thin(q, tol, True), True) for q in loops)
    shell = tidy(outline, 0.09)
    dark = blur(np.where(hit, (lit < spec.get("dark", 0.0)).astype(float), 0), 11) * hit
    shades = [q for q in map(conv, march(dark, 0.5)) if area(q) > 25]
    shown = np.zeros(len(P0))
    marks = nail_mask(spec["sliver"]) if "sliver" in spec else NAILS
    for f in spec.get("nails", tuple(FINGERS)):
        shown = np.maximum(shown, marks * (W0[:, NAMES.index(f"finger{FINGERS[f]}-3.L")] > 0.5))
    nails = blur(np.where(hit, (at(shown) > 1).astype(float), 0), 2) * hit
    nail = [q for q in map(conv, march(nails, 0.5)) if area(q) > 1.0]
    # Inner lines follow the places where one part of the hand passes in front of another.
    lines = borders(at(OWNER), depth, hit, px, spec.get("fold", 1.3))
    if "open" in spec:
        lines = open_base(lines, xy, *spec["open"])
    if "drop" in spec:
        # Leave out every inner line that belongs to the named fingers.
        lines = borders(
            at(OWNER),
            depth,
            hit,
            px,
            spec.get("fold", 1.3),
            [list(FINGERS).index(f) for f in spec["drop"]],
            spec.get("short", 9),
        )
    body = [f'  <path d="{shell}" fill="{SKIN}" fill-rule="evenodd"/>']
    if shades:
        body.append(f'  <path d="{tidy(shades, 0.12)}" fill="{DEEP}" fill-rule="evenodd"/>')
    if nail:
        body.append(
            f'  <path d="{tidy(nail, 0.07)}" fill="{NAIL}" stroke="{LINE}" stroke-width="0.8" stroke-linejoin="round"/>'
        )
    marks = crease_lines(palm_creases(spec.get("creases", ())), xy, V[:, 2] * s, depth, px)
    marks += crease_lines(knuckle_marks(spec.get("knuckles", ())), xy, V[:, 2] * s, depth, px, True)
    for q in marks:
        body.append(
            f'  <path d="{smooth(thin(q, 0.1, False), False)}" fill="none" stroke="{LINE}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    pen = f'fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round"'
    body += [f'  <path d="{smooth(thin(q, 0.12, False), False)}" {pen} stroke-width="1.2"/>' for q in lines]
    if "front" in spec:
        # The cut lies over the back layer of the same hand, so it needs no line. Only the web beside the
        # fingers lies free on the held thing and keeps its line.
        columns = np.where(hit.any(0))[0]
        web = columns[0] + spec.get("web", 0.5) * (columns[-1] - columns[0])
        for loop in march(solid, 0.5):
            for q in runs(np.array(loop), [p[0] < web or open_side(p, whole, back, hit) for p in loop], px, 3):
                body.append(f'  <path d="{smooth(thin(q, 0.09, False), False)}" {pen} stroke-width="1.7"/>')
    else:
        body.append(f'  <path d="{shell}" {pen} stroke-width="1.7"/>')
    a = " ".join(f"{v:g}" for v in spec.get("anchor", spec["at"]))
    # Record the real length of each finger from its knuckle, as a share of the whole hand. The first thumb bone lies in the palm.
    size = {
        f: sum((ENDS[f"finger{n}-{j}.L"][1] - ENDS[f"finger{n}-{j}.L"][0]).length for j in range(1 + (n == 1), 4))
        * SCALE
        for f, n in FINGERS.items()
    }
    digits = " ".join(f"{f} {v:.2f}" for f, v in size.items())
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" data-anchor="{a}" data-digits="{digits}">\n  <title>{title}</title>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )
    ys, xs = np.where(hit)
    print(
        "DREW",
        name,
        "x",
        round(xs.min() * px),
        round(xs.max() * px),
        "y",
        round(ys.min() * px),
        round(ys.max() * px),
        "lines",
        len(lines),
    )


def soften(mask, share):
    """Soften a mask with three box filters whose half width is a share of the picture."""
    r = max(1, int(share * N))
    out = mask.astype(float)
    for _ in range(3):
        for axis in (0, 1):
            total = np.cumsum(np.pad(out, [(r + 1, r) if a == axis else (0, 0) for a in (0, 1)]), axis)
            size = total.shape[axis]
            out = (np.take(total, range(2 * r + 1, size), axis) - np.take(total, range(size - 2 * r - 1), axis)) / (
                2 * r + 1
            )
    return out


def open_side(point, whole, back, hit):
    """Tell whether the hand really ends at this point of the front layer, or only passes behind."""
    x, y = round(point[0]), round(point[1])
    y0, y1, x0, x1 = max(0, y - 7), min(N, y + 8), max(0, x - 7), min(N, x + 8)
    if min(y, x) < 8 or max(y, x) > N - 9:
        return False
    if not whole[y0:y1, x0:x1].all():
        return True
    inside, outside = hit[y0:y1, x0:x1], ~hit[y0:y1, x0:x1]
    if not inside.any() or not outside.any():
        return False
    part = back[y0:y1, x0:x1]
    return part[inside].mean() - part[outside].mean() > 5


def open_base(lines, xy, finger, share):
    """Leave out the line across the base of a finger, so that the finger grows out of the hand."""
    own = W0[:, NAMES.index(f"finger{FINGERS[finger]}-3.L")] > 0.5
    root = W0[:, NAMES.index(f"finger{FINGERS[finger]}-2.L")] > 0.5
    tip, base = xy[own].mean(0), xy[root].mean(0)
    way = base - tip
    out = []
    for q in lines:
        run = []
        for v in q:
            if (np.array(v) - tip) @ way / (way @ way) < share:
                run.append(v)
                continue
            if len(run) > 8:
                out.append(run)
            run = []
        if len(run) > 8:
            out.append(run)
    return out


def borders(owner, depth, hit, px, fold, drop=(), short=9):
    """Draw the visible edge of each finger where it lies against another part of the hand."""
    label = np.where(hit & (owner.max(2) > 0.5), owner.argmax(2), -1)
    out = []
    for f in range(owner.shape[2]):
        if f in drop:
            continue
        mask = blur((label == f).astype(float), 3)
        for loop in march(mask, 0.5):
            Q = np.array(loop)
            if len(Q) < 60:
                continue
            for _ in range(6):
                Q = (np.roll(Q, 1, 0) + 2 * Q + np.roll(Q, -1, 0)) / 4
            along = np.roll(Q, -4, 0) - np.roll(Q, 4, 0)
            side = np.c_[along[:, 1], -along[:, 0]] / np.maximum(np.linalg.norm(along, axis=1, keepdims=True), 1e-9)
            keep = [edge(f, q, n, label, depth, hit, fold) for q, n in zip(Q, side)]
            out += runs(Q, keep, px, short)
    return out


def edge(f, q, n, label, depth, hit, fold):
    """Tell whether another part lies behind the finger at this point."""

    def look(d):
        x, y = (q + n * d + 0.5).astype(int)
        return (y, x) if 0 <= x < N and 0 <= y < N else None

    a, b = look(6), look(-6)
    if a is None or b is None or not (hit[a] and hit[b]):
        return False
    inner, outer = (a, b) if label[a] == f else (b, a)
    if label[inner] != f or label[outer] == f or any(p is None or not hit[p] for p in (look(12), look(-12))):
        return False
    drop = depth[inner] - depth[outer]
    if label[outer] >= 0:
        return drop > 0 or (drop > -1.6 and f < label[outer])
    return drop > fold


def runs(Q, keep, px, short=9):
    """Collect the kept stretches of a closed loop and bridge short gaps."""
    n = len(Q)
    if not any(keep):
        return []
    start = next((i for i in range(n) if not any(keep[(i + k) % n] for k in range(12))), 0)
    out, run, gap = [], [], 0
    for i in range(n + 1):
        k = (start + i) % n
        if i < n and keep[k]:
            run.append(k)
            gap = 0
            continue
        gap += 1
        if run and (gap > 12 or i == n):
            pts = [tuple((Q[m] + 0.5) * px) for m in run]
            if sum(math.dist(a, b) for a, b in pairwise(pts)) > short:
                out.append(pts)
            run = []
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    print("frame", X, Y, Z, "thumb", [round((ENDS["finger1-3.L"][1] - WRIST).dot(a), 2) for a in (X, Y, Z)])
    tips = {f: ENDS[f"finger{n}-3.L"][1] for f, n in FINGERS.items()}
    wanted = ARGS[2:]
    for key, (title, spec) in poses(P0, W0, NAMES, FINGERS).items():
        if not wanted or key in wanted:
            draw(key, spec, title)
