"""Joint angles in degrees for the shared hands: (knuckle, middle joint, end joint, spread), thumb adds a swing."""

import numpy as np


def poses(points, weights, names, fingers):
    """Return the title and the pose of every shared hand."""

    def tip(*which):
        """Find the middle of some fingertips on the page."""

        def find(_, xy):
            spots = []
            for f in which:
                own = weights[:, names.index(f"finger{fingers[f]}-3.L")] > 0.9
                spots.append(xy[own].mean(0))
            return np.mean(spots, axis=0)

        return find

    def pads(*which):
        """Find the middle of some fingertips, rounded to a tenth."""

        def find(_, xy):
            own = [weights[:, names.index(f"finger{fingers[f]}-3.L")] > 0.8 for f in which]
            return np.mean([xy[mask].mean(0).round(1) for mask in own], axis=0)

        return find

    def edge_of(*which):
        """Find the front of the fingertips, where they lie against the side of a thing."""

        def find(_, xy):
            own = sum(weights[:, names.index(f"finger{fingers[f]}-{j}.L")] for f in which for j in (2, 3)) > 0.9
            return np.array([xy[own][:, 0].min(), xy[own][:, 1].mean()])

        return find

    def middle(_, xy):
        return xy[weights[:, names.index("metacarpal2.L")] > 0.5].mean(0)

    def same(a, b, c, spread=(0, 0, 0, 0)):
        return dict(zip(("index", "middle", "ring", "little"), ((a, b, c, s) for s in spread)))

    def roll(degrees):
        a = np.radians(degrees)
        return (-np.sin(a), 0, np.cos(a))

    hands = {
        "pinch": (
            "Pinch between thumb and finger",
            {
                "index": (58, 22, 5, 0),
                "middle": (46, 28, 14, 0),
                "ring": (36, 32, 16, 2),
                "little": (28, 34, 18, 5),
                "thumb": (-10, 0, 0, 10, 0),
                "meet": ("index", 0.115),
                "view": (0, 0.92, 0.38),
                "up": roll(36),
                "size": 88,
                "at": (56, 90),
                "touch": tip("thumb", "index"),
                "arm": 0.12,
                "sliver": {f: (1.3, -0.3) for f in ("index", "middle", "ring", "little")},
            },
        ),
        "press": (
            "Press down with a flat hand",
            {
                **same(4, 4, 2),
                "thumb": (0, 5, 0, -12, 0),
                "wrist": (-44, 0),
                "view": (0.05, 0.85, 0.5),
                "up": roll(66),
                "size": 78,
                "at": (26, 84),
                "touch": tip("index"),
                "arm": 0.3,
            },
        ),
        "hold": (
            "Hold from below",
            {
                **same(5, 7, 4, (-3, 0, 3, 6)),
                "thumb": (0, 0, 0, -30, -10),
                "view": (0.1, 0.8, -0.6),
                "up": (0, 0, -1),
                "mirror": True,
                "size": 71,
                "at": (31, 56),
                "touch": tip("middle"),
                "arm": 0.02,
                "dark": -0.2,
                "nails": (),
                "creases": ("palm",),
            },
        ),
        "palm": (
            "Show the open palm",
            {
                **same(2, 4, 3, (-4, 0, 3, 6)),
                "thumb": (0, 0, 0, -28, -8),
                "view": (0, 0, -1),
                "up": (1, 0, 0),
                "mirror": True,
                "size": 84,
                "at": (50, 60),
                "touch": middle,
                "arm": 0.05,
                "nails": (),
                "creases": ("palm", "index", "middle", "ring", "little"),
            },
        ),
        "point": (
            "Point or touch with one finger",
            {
                **same(60, 88, 10),
                "index": (-8, -8, -4, 0),
                "thumb": (0, 14, 30, 0, 4),
                "view": (0, 0.8, -0.6),
                "up": (1, 0, 0),
                "mirror": True,
                "size": 77,
                "at": (41, 6.5),
                "touch": tip("index"),
                "arm": 0.27,
                "fold": 0.8,
                "dark": -0.4,
                "sliver": {"index": (1.2, -0.18)},
                "creases": ("index",),
                "open": ("thumb", 1.0),
            },
        ),
        "grip": (
            "Hold tight around something",
            {
                **same(66, 72, 30),
                "thumb": (0, 14, 24, 4, -9),
                "view": (0.35, -0.05, -0.93),
                "up": (0, 1, 0),
                "size": 88,
                "at": (34, 55),
                "touch": tip("middle"),
                "arm": 0.28,
                "fold": 0.02,
                "sliver": {"thumb": (1.0, 0.0)},
                "drop": ("thumb",),
                "creases": ("palm",),
                "knuckles": (("index", 3), ("middle", 3), ("ring", 3), ("little", 3)),
                "short": 3,
            },
        ),
        "grip-fingers": (
            "The fingers of the grip, in front of the held object",
            {
                **same(66, 72, 30),
                "thumb": (0, 14, 24, 4, -9),
                "view": (0.35, -0.05, -0.93),
                "up": (0, 1, 0),
                "size": 88,
                "at": (34, 55),
                "touch": tip("middle"),
                "arm": 0.28,
                "fold": 0.02,
                "sliver": {"thumb": (1.0, 0.0)},
                "drop": ("thumb",),
                "creases": (),
                "only": ("index", "middle", "ring", "little"),
                "knuckles": (("index", 3), ("middle", 3), ("ring", 3), ("little", 3)),
                "short": 3,
            },
        ),
        "push": (
            "Push the side of a thing",
            {
                **same(10, 14, 8),
                "thumb": (0, 10, 10, 10, 0),
                "wrist": (-50, 0),
                "view": (0, 0.95, 0.3),
                "up": roll(160),
                "mirror": True,
                "size": 74,
                "at": (10, 72),
                "touch": edge_of("index", "thumb"),
                "arm": 0.36,
            },
        ),
        "span": (
            "Hold a wide thing between thumb and fingers",
            {
                "index": (32, 24, 12, 0),
                "middle": (31, 26, 13, 0),
                "ring": (30, 28, 14, 1),
                "little": (28, 30, 15, 3),
                "thumb": (0, 0, 0, 10, 0),
                "meet": ("index", 0.5),
                "view": (0, 0.92, 0.38),
                "up": roll(24),
                "size": 84,
                "at": (44, 86),
                "touch": tip("thumb", "index"),
                "arm": 0.12,
                "nails": ("thumb", "index", "middle"),
                "sliver": {f: (1.3, -0.3) for f in ("index", "middle")},
            },
        ),
        "grab": (
            "Hold a wide thing from behind",
            {
                **same(14, 30, 42, (-2, 0, 2, 4)),
                "thumb": (10, 10, 20, 45, 20),
                "view": (0.1, 0.1, -1),
                "up": (0, 1, 0),
                "size": 88,
                "at": (12, 50),
                "anchor": (62, 50),
                "touch": tip("middle"),
                "arm": 0.2,
                "creases": ("palm",),
            },
        ),
        "grab-front": (
            "The thumb of the grab, in front of the held thing",
            {
                **same(14, 30, 42, (-2, 0, 2, 4)),
                "thumb": (10, 10, 20, 45, 20),
                "view": (0.1, 0.1, -1),
                "up": (0, 1, 0),
                "size": 88,
                "at": (12, 50),
                "anchor": (62, 50),
                "touch": tip("middle"),
                "arm": 0.2,
                "creases": (),
                "front": 99,
                "thumb_share": 0.05,
                "web": 0.5,
                "round": 0.05,
            },
        ),
        "plunge": (
            "Push a plunger with the thumb",
            {
                "index": (28, 38, 35, 0),
                "middle": (26, 44, 40, 0),
                "ring": (70, 80, 35, 1),
                "little": (74, 80, 35, 3),
                "thumb": (0, 0, 10, 10, 0),
                "meet": ("index", 0.6),
                "view": (0, 0.92, 0.38),
                "up": roll(0),
                "size": 84,
                "at": (60, 80),
                "anchor": (55.5, 76),
                "touch": tip("thumb"),
                "arm": 0.12,
                "drop": ("thumb",),
                "nails": ("thumb", "index", "middle"),
                "sliver": {f: (1.3, -0.3) for f in ("index", "middle")},
            },
        ),
        "thumb-up": (
            "Hold up the thumb",
            {
                **same(72, 84, 40),
                "thumb": (0, 0, 0, -30, -20),
                "view": (0.35, -0.05, -0.93),
                "up": (0, 1, 0),
                "size": 100,
                "at": (40, 10),
                "touch": tip("thumb"),
                "arm": 0.28,
                "fold": 0.02,
                "sliver": {"thumb": (1.0, 0.0)},
                "creases": (),
                "knuckles": (("index", 3), ("middle", 3), ("ring", 3), ("little", 3)),
                "short": 3,
            },
        ),
    }
    cut = {
        "index": (30, 52, 26, 2),
        "middle": (36, 56, 28, 0),
        "ring": (62, 60, 30, 0),
        "little": (72, 60, 32, 2),
        "thumb": (0, 2, 6, -14, -4),
        "view": (0.1, 0.3, 0.95),
        "up": (0, 1, 0),
        "size": 80,
        "at": (56, 54),
        "touch": middle,
        "arm": 0.2,
        "nails": ("thumb",),
    }
    writing = {
        "index": (40, 36, 8, 0),
        "middle": (56, 50, 16, 0),
        "ring": (70, 60, 26, 1),
        "little": (74, 64, 28, 3),
        "thumb": (0, 14, 14, 10, 0),
        "meet": ("index", 0.12),
        "view": (0, 0.92, 0.38),
        "up": roll(-45),
        "size": 80,
        "at": (26, 62),
        "touch": pads("thumb", "index"),
        "arm": 0.12,
        "nails": ("thumb", "index", "middle"),
        "sliver": {f: (1.3, -0.3) for f in ("index", "middle")},
    }
    edge = {
        **same(20, 14, 6, (0, 0, 1, 3)),
        "thumb": (-5, 5, 5, 10, 0),
        "meet": ("index", 0.2),
        "view": (0, 0.8, 0.6),
        "up": roll(-60),
        "size": 80,
        "at": (26, 50),
        "touch": pads("thumb", "index"),
        "arm": 0.12,
        "sliver": {f: (1.3, -0.3) for f in ("index", "middle", "ring", "little")},
    }
    front = {"front": 99, "thumb_share": 0.05, "web": 0.0, "round": 0.03}
    # remake.py puts the scissors into the cutting hand and turns the hand on an edge.
    hands |= {
        "cut": ("Cut with scissors", cut),
        "write": ("Hold a pencil", writing),
        "write-front": ("The fingertips in front of the pencil", {**writing, **front, "tips": ("index",)}),
        "edge": ("Hold the edge of a board", edge),
        "edge-front": ("The thumb on top of the board", {**edge, **front}),
    }
    return hands
