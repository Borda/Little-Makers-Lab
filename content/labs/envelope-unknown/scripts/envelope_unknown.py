"""Model three closed envelopes with two loose cards and check the card count that the game relies on.

Purpose: Check that 20 cards cut from one A4 sheet fit the envelopes and that every total names one hidden share.
Scope: Work in centimetres from the prepared geometry. The envelopes stand upright in a row with the flap
    towards the player. Each holds the same number of flat cards. The two loose cards lie in front.
    The check tests the arithmetic of the game for every allowed share. It does not simulate a friend's guess.
Usage: Run make model envelope-unknown or make render envelope-unknown from the project root.
Outputs: Print the cutting grid, the card fit, the stack thickness and the totals for each allowed share.
Failure: Reject a grid larger than the sheet, a card that does not fit an envelope, a share that needs more than
    20 cards or two shares that give the same total.
Used by: The studio for the envelope card and the chapter preview.
"""

from geometry import check_length, mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def _check_cards(d):
    """Check that the grid of cards fits the sheet and that each card fits in an envelope."""
    card = d["card"]
    width, height = d["grid_columns"] * card, d["grid_rows"] * card
    if width > d["sheet_width"] or height > d["sheet_height"]:
        raise ValueError("The grid of cards must fit on the A4 sheet")
    total = d["grid_columns"] * d["grid_rows"]
    inner = (d["envelope_width"] - 2 * d["seam"], d["envelope_height"] - 2 * d["seam"])
    if card >= min(inner):
        raise ValueError("A card must lie flat inside an envelope")
    most = d["share_max"] * d["envelopes"] + d["loose"]
    if most > total:
        raise ValueError("The largest share needs more cards than the sheet gives")
    print(
        f"Grid {d['grid_columns']} × {d['grid_rows']} of {card:g} cm uses {width:g} × {height:g} cm "
        f"of the {d['sheet_width']:g} × {d['sheet_height']:g} cm sheet; {total} cards"
    )
    print(f"Card {card:g} cm leaves {min(inner) - card:.1f} cm inside an envelope of {min(inner):.1f} cm")
    return total


def _check_totals(d, total):
    """Check that each share gives its own total and that the total names the share again."""
    totals = {}
    for share in range(d["share_min"], d["share_max"] + 1):
        count = d["envelopes"] * share + d["loose"]
        if count > total:
            raise ValueError(f"A share of {share} needs {count} cards, but only {total} exist")
        if (count - d["loose"]) % d["envelopes"] or (count - d["loose"]) // d["envelopes"] != share:
            raise ValueError(f"The total {count} does not name the share {share}")
        totals[share] = count
    if len(set(totals.values())) != len(totals):
        raise ValueError("Two shares must not give the same total")
    print("Totals with 3 envelopes and 2 loose cards: " + ", ".join(f"{s} each gives {c}" for s, c in totals.items()))
    extra = {s: d["extra_envelopes"] * s + d["extra_loose"] for s in range(d["share_min"], d["share_max"] + 1)}
    fits = {s: count for s, count in extra.items() if count <= total}
    if not fits or len(set(fits.values())) != len(fits):
        raise ValueError("The four-envelope challenge needs a share that fits and gives its own total")
    print("Challenge with 4 envelopes and 3 loose cards: " + ", ".join(f"{s} each gives {c}" for s, c in fits.items()))


def _envelope(d, centre_x, surface, flap, stack):
    """Stand one closed envelope on the table with the flap towards the player and the cards bulging it."""
    thickness = 2 * d["paper"] + stack * d["paper"]
    w, h = d["envelope_width"], d["envelope_height"]
    body = box("Envelope", (centre_x, 0, thickness / 2), (w, h, thickness), surface, 0.01)
    top = thickness + 0.004
    depth = d["flap_depth"]
    vertices = [(centre_x - w / 2, -h / 2, top), (centre_x + w / 2, -h / 2, top), (centre_x, -h / 2 + depth, top)]
    mesh_object("Flap", vertices, [(0, 1, 2)], flap)
    check_length("Envelope width", round(mesh_bounds(body)[0][1] - mesh_bounds(body)[0][0], 4), w)
    return body, thickness


def assemble() -> None:
    """Place three envelopes holding four cards each, two loose cards and a pencil on a table."""
    d = dimensions()
    total = _check_cards(d)
    _check_totals(d, total)
    kraft = material("Kraft envelope", (0.5, 0.27, 0.1), (14, 14, 14), 0.004)
    flap = material("Kraft flap", (0.33, 0.16, 0.06), (14, 14, 14), 0.004)
    ivory = material("Ivory card", (0.85, 0.8, 0.62), (16, 16, 16), 0.002)
    step = d["envelope_width"] + d["envelope_gap"]
    bodies = []
    for index in range(d["envelopes"]):
        body, thickness = _envelope(d, (index - 1) * step, kraft, flap, d["share_shown"])
        bodies.append(body)
    print(
        f"Envelope with {d['share_shown']} cards is {thickness:.3f} cm thick; the stack is {d['share_shown'] * d['paper']:.3f} cm"
    )
    first, last = mesh_bounds(bodies[0])[0][0], mesh_bounds(bodies[-1])[0][1]
    if mesh_bounds(bodies[0])[0][1] >= mesh_bounds(bodies[1])[0][0]:
        raise ValueError("The envelopes must not touch")
    print(f"Row of envelopes {last - first:.1f} cm wide with {d['envelope_gap']:g} cm between them")
    front = -d["envelope_height"] / 2 - d["card"] / 2 - 3.5
    cards = []
    for index, shift in enumerate((-6.2, 0.4)):
        card = box(
            f"Loose card {index + 1}", (shift, front, d["paper"] / 2), (d["card"], d["card"], d["paper"]), ivory, 0.004
        )
        card.rotation_euler = (0, 0, (-0.12, 0.2)[index])
        cards.append(card)
    nearest = max(mesh_bounds(card)[1][1] for card in cards)
    gap = -d["envelope_height"] / 2 - nearest
    if gap <= 0:
        raise ValueError("Loose cards must lie clear of the envelopes")
    print(f"Two loose cards lie {gap:.1f} cm in front of the envelopes")
    ink = material("Pencil", (0.95, 0.72, 0.12), (10, 10, 10), 0.002, 0.4)
    pencil = box(
        "Pencil",
        (9.5, front + 0.5, d["pencil_radius"]),
        (d["pencil_length"], d["pencil_radius"] * 2, d["pencil_radius"] * 2),
        ink,
        0.12,
    )
    pencil.rotation_euler = (0, 0, 0.1)
    tabletop = material("Blue tabletop", (0.075, 0.27, 0.34), (2, 15, 15), 0.012)
    box("Table", (0, 0, -0.5), (d["table"], d["table"], 1), tabletop, 0.06)
    light((-30, -40, 60), (0, -3, 0), 28000, 40)
    light((40, 25, 52), (0, -3, 0), 14000, 40)
