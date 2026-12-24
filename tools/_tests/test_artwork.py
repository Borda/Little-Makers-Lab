"""Check the rules that keep hands, tools, number labels and age claims honest."""

import re

import artwork
import pytest
import typeset
import yaml

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 280">{}</svg>'
LABEL = '<text font-family="Noto Sans, sans-serif" font-size="30"{}>{}</text>'
LINE = '<path d="M0 0H9"/>'


@pytest.fixture
def lab(tmp_path, monkeypatch):
    """Write one small lab and let the rules read it in place of the real collection."""
    monkeypatch.setattr(artwork, "LABS", tmp_path)

    def write(drawing="", age="7–12", challenges=None, materials=(), name="walkthrough.svg"):
        folder = tmp_path / "sample"
        for part in ("drawings", "langs"):
            (folder / part).mkdir(parents=True, exist_ok=True)
        meta = {"layout": "card", "image": "drawings/cover.svg", "age": age}
        text = {
            "challenges": challenges or {"child": "a", "teen": "b"},
            "materials": [{"item": item} for item in materials],
            "tools": [],
        }
        (folder / "meta.yaml").write_text(yaml.safe_dump(meta), encoding="utf-8")
        (folder / "langs/cs.yaml").write_text(
            yaml.safe_dump(text, allow_unicode=True, sort_keys=False), encoding="utf-8"
        )
        (folder / "drawings" / name).write_text(SVG.format(drawing), encoding="utf-8")
        return "sample"

    return write


@pytest.mark.parametrize("slug", artwork.slugs())
def test_no_lab_has_a_defect(slug):
    """Demand zero faults from every rule in every lab."""
    faults = [f"{rule}: {fault}" for rule, find in artwork.RULES.items() for fault in find(slug)]
    assert not faults, "\n".join(faults)


@pytest.mark.parametrize("slug", artwork.slugs())
def test_symbols_match_the_shared_drawings(slug):
    """Reject a hand or tool that was edited inside one lab."""
    for path in artwork.drawings(slug):
        source = path.read_text(encoding="utf-8")
        assert artwork.synced(source) == source, f"Run tools/artwork.py sync {slug}"


def test_every_supply_entry_has_an_icon():
    """Keep the word list and the icon set in step."""
    names = artwork.read(artwork.GUIDE / "supplies.yaml")
    assert set(names) <= set(typeset.MARKS)
    assert {f"supplies/{path.stem}" for path in (artwork.GUIDE / "supplies").glob("*.svg")} <= set(typeset.MARKS)


@pytest.mark.parametrize(
    ("drawing", "message"),
    [
        (LABEL.format("", "18"), "has no role"),
        (LABEL.format(' data-role="count"', "8"), "should read as a count"),
        (LABEL.format(' data-role="measure"', "18"), "needs a unit"),
        (LABEL.format(' data-role="measure"', "18 cm"), "needs a dimension line"),
        ('<g data-symbol="step/2">x</g>', "step marks run [2]"),
    ],
)
def test_unclear_number_is_reported(lab, drawing, message):
    """Report the bare heights that once sat below the cable car."""
    assert message in artwork.label_faults(lab(drawing))[0]


def test_clear_numbers_pass(lab):
    """Accept a dimension, a count and ordered steps."""
    text = LABEL.format(' data-role="measure"', "18 cm")
    measure = f'<g data-role="dimension">{LINE}{text}</g>'
    steps = '<g data-symbol="step/1"/><g data-symbol="step/2"/>'
    assert artwork.label_faults(lab(measure + LABEL.format(' data-role="count"', "8×") + steps)) == []


def test_improvised_hand_is_reported(lab):
    """Reject a drawn hand, but accept a face and a shared hand."""
    shape = '<path fill="#F4C9A6" d="M0 0Q1 1 2 2Z"/>'
    assert artwork.hand_faults(lab(shape))
    assert not artwork.hand_faults(lab(f'<g data-role="person">{shape}</g><g data-symbol="hands/point">{shape}</g>'))


@pytest.mark.parametrize(
    ("age", "groups", "message"),
    [
        ("7–12", ["young", "child", "teen"], "challenges for young, child, teen"),
        ("8–12", ["child", "teen"], "cuts through an age group"),
        ("4–12", ["child", "teen"], "range covers young, child, teen"),
    ],
)
def test_false_age_claim_is_reported(lab, age, groups, message):
    """Reject a challenge outside the promised ages and a range that splits a group."""
    assert message in artwork.age_faults(lab(age=age, challenges=dict.fromkeys(groups, "x")))[0]


@pytest.mark.parametrize(
    ("item", "message"),
    [("✏️ pastelky", "should use 🌈"), ("2 vajíčka", "has no picture"), ("📄 kvádr", "is missing from")],
)
def test_wrong_supply_picture_is_reported(lab, item, message):
    """Reject a missing, wrong or unknown picture."""
    assert message in artwork.supply_faults(lab(materials=[item]))[0]


def test_dashed_stroke_is_reported(lab):
    """Reject a fold line that would print like a cut."""
    lab('<path d="M0 0H90" stroke="#C0392B" stroke-dasharray="5 4"/>')
    assert "prints solid" in artwork.dash_faults("sample")[0]


@pytest.mark.parametrize(("x", "fault"), [(16, True), (20, False)])
def test_cut_off_step_mark_is_reported(lab, x, fault):
    """Keep the whole circle of a step mark inside the picture."""
    mark = f'<g data-symbol="step/1" transform="translate({x} 50)">x</g>'
    assert bool(artwork.badge_faults(lab(mark))) is fault


def test_tool_missing_from_the_supplies_is_reported(lab):
    """Ask for the pencil that a step needs, or for something else that writes."""
    slug = lab(materials=["📄 1 papír"])
    path = artwork.LABS / slug / "langs/cs.yaml"
    text = artwork.read(path)
    path.write_text(yaml.safe_dump({**text, "steps": ["Zapiš tip."]}, allow_unicode=True), encoding="utf-8")
    assert "a pencil" in artwork.tool_faults(slug)[0]
    text["materials"].append({"item": "🖊️ Fix"})
    path.write_text(yaml.safe_dump({**text, "steps": ["Zapiš tip."]}, allow_unicode=True), encoding="utf-8")
    assert not artwork.tool_faults(slug)


def test_small_label_is_reported(lab):
    """Measure the printed size through nested scales."""
    label = '<text x="9" y="50" font-family="Noto Sans, sans-serif" font-size="30">3</text>'
    assert artwork.font_faults(lab(f'<g transform="scale(.5)">{label}</g>'))
    assert not artwork.font_faults(lab(label.replace('"30"', '"40"')))


@pytest.mark.parametrize(
    "drawing",
    [
        '<g id="h" data-symbol="hands/point"><!-- end hands/point --></g>',
        '<g data-symbol="hands/point"><!-- end hands/point --><path d="M0 0H9"/></g>',
        '<g data-symbol="hands/point"></g><!-- end hands/point -->',
        '<g data-symbol="hands/point" transform="scale(3 .4)"><!-- end hands/point --></g>',
    ],
)
def test_disguised_symbol_is_refused(drawing):
    """Refuse hidden extras, a misplaced end mark and a stretched copy."""
    with pytest.raises(ValueError, match="symbol|proportions"):
        artwork.synced(SVG.format(drawing))


@pytest.mark.parametrize("paint", ['stroke="#F2C09A"', 'style="fill:#f2c09a"'])
def test_skin_tone_is_found_in_any_paint(lab, paint):
    """Read outlines and inline styles as well as fills."""
    assert artwork.hand_faults(lab(f'<path d="M0 0H9" {paint}/>'))


@pytest.mark.parametrize(("role", "text"), [("part", "18 cm"), ("reading", "18 cm"), ("part", "8×"), ("part", "18")])
def test_length_cannot_hide_behind_another_role(lab, role, text):
    """Keep the unit and line rule for every length."""
    assert artwork.label_faults(lab(LABEL.format(f' data-role="{role}"', text)))


@pytest.mark.parametrize("text", ["1 000 ml", "25 cm²", "3 min 20 s", "5 km/h", "440 Hz"])
def test_common_quantities_pass(lab, text):
    """Accept the units that the labs use."""
    assert not artwork.label_faults(lab(LABEL.format(' data-role="measure"', text)))


def test_blank_challenge_is_reported(lab):
    """Treat an empty prompt as a missing age group."""
    assert "range covers child, teen" in artwork.age_faults(lab(challenges={"child": "a", "teen": ""}))[0]


def test_translation_shows_the_same_pictures(lab):
    """Compare every translated list with the Czech one."""
    slug = lab(materials=["✏️ tužka"])
    text = artwork.read(artwork.LABS / slug / "langs/cs.yaml")
    text["materials"] = [{"item": "✂️ pencil"}]
    (artwork.LABS / slug / "langs/en.yaml").write_text(yaml.safe_dump(text, allow_unicode=True), encoding="utf-8")
    assert "en.yaml: item 1" in artwork.supply_faults(slug)[0]


def test_solid_stroke_passes(lab):
    """Accept a drawing that turns dashes off."""
    assert not artwork.dash_faults(lab('<path d="M0 0H90" stroke-dasharray="none"/>'))


@pytest.mark.parametrize(("adult", "allowed"), [(1, True), (2, False)])
def test_adult_does_at_most_a_fifth(lab, adult, allowed):
    """Count the sentences that hand the work to an adult."""
    slug = lab()
    path = artwork.LABS / slug / "langs/cs.yaml"
    steps = ["🧑 Dospělý to udělá."] * adult + ["Postav věž."] * (5 - adult)
    path.write_text(yaml.safe_dump(artwork.read(path) | {"steps": steps}, allow_unicode=True), encoding="utf-8")
    assert (not artwork.help_faults(slug)) is allowed


@pytest.mark.parametrize(("size", "allowed"), [(160, True), (90, False)])
def test_small_parts_on_a_sheet_are_reported(lab, size, allowed):
    """Ask for parts that fill the printed page beside the calibration square."""
    slug = lab()
    sheet = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 215">{}</svg>'
    parts = f'<path d="M0 0H{size}V40H0Z" fill="#EEEEEE"/><rect x="100" y="160" width="50" height="50"/>'
    (artwork.LABS / slug / "drawings/craft.svg").write_text(sheet.format(parts), encoding="utf-8")
    assert (not artwork.sheet_faults(slug)) is allowed


def test_lab_without_a_next_lab_is_reported(lab):
    """Ask each lab for an easier start and a way on."""
    faults = artwork.trail_faults(lab())
    assert "meta.yaml: next does not name another lab" in faults
    assert "cs.yaml: easier is missing" in faults


def test_reused_build_is_named(lab):
    """Keep the title that the chapter links back to the earlier build."""
    path = lab()
    folder = artwork.LABS / path if isinstance(path, str) else path
    meta = folder / "meta.yaml"
    meta.write_text(meta.read_text(encoding="utf-8") + "\nreuse: other-lab\n", encoding="utf-8")
    other = artwork.LABS / "other-lab/langs"
    other.mkdir(parents=True)
    (other / "cs.yaml").write_text("title: Dvojče\n", encoding="utf-8")
    assert "cs.yaml: the last page does not name Dvojče" in artwork.trail_faults(folder.name)


def test_age_columns_follow_the_range():
    """Print one column for each promised group and keep the easier start outside them."""
    project = artwork.read(artwork.CONTENT / "project.yaml")
    text = {
        "challenges": {"child": "Měř", "teen": "Změň"},
        "easier": "Mladší hlásí stanice.",
        "easier_label": "Snazší:",
    }
    fields, _ = typeset._age_fields({"age": "7–12"}, text, project)
    assert fields["age_columns"] == "2"
    assert "👶" not in fields["age_prompts"]
    assert "hlásí stanice" in fields["easier_line"]
    assert fields["next_line"] == ""
    with pytest.raises(ValueError, match="age group"):
        typeset._age_fields({"age": "7–12"}, {"challenges": {"adult": "x"}}, project)


@pytest.mark.parametrize(("width", "faults"), [(18, 0), (60, 1)])
def test_closed_fist_holds_only_thin_things(lab, width, faults):
    """Accept a fist round a stick and report one that floats on a bottle."""
    layers = [
        f'<g data-symbol="hands/{name}" transform="translate(50 50)"><!-- end hands/{name} --></g>'
        for name in ("grip", "grip-fingers")
    ]
    thing = f'<rect x="{50 - width / 2}" y="0" width="{width}" height="100" fill="#5FB4EE"/>'
    assert len(artwork.grip_faults(lab(thing.join(layers)))) == faults
    assert artwork.grip_faults(lab(thing + layers[0]))


@pytest.mark.parametrize(("x", "faults"), [(120, 1), (260, 0)])
def test_pinch_never_writes(lab, x, faults):
    """Report a pinch on a pencil inside a moved and enlarged group, and leave a pinch far from its tip alone."""
    pencil = '<g data-symbol="supplies/pencil" transform="translate(10 0) rotate(-45)"></g>'
    hand = f'<g data-symbol="hands/pinch" transform="translate({x} 100) rotate(80) scale(0.8 0.8)"></g>'
    drawing = f'<g transform="translate(80 90) scale(2)">{pencil}</g>{hand}'
    assert len(artwork.pen_faults(lab(drawing))) == faults


@pytest.mark.parametrize("pose", ["edge", "grab", "write"])
def test_layered_hand_needs_both_layers(lab, pose):
    """Report a hand without its fingers in front of the held thing, or with them in another place."""
    back = f'<g data-symbol="hands/{pose}" transform="translate(9 9)"></g>'
    front = f'<g data-symbol="hands/{pose}-front" transform="translate(9 9)"></g>'
    assert not artwork.hand_faults(lab(back + front))
    assert artwork.hand_faults(lab(back))
    assert artwork.hand_faults(lab(back + front.replace("9 9", "8 9")))


@pytest.mark.parametrize(
    "pose",
    [
        "cut",
        "edge",
        "edge-front",
        "grab",
        "grab-front",
        "grip",
        "grip-fingers",
        "hold",
        "palm",
        "pinch",
        "plunge",
        "point",
        "press",
        "push",
        "span",
        "write",
        "write-front",
    ],
)
def test_hand_keeps_human_proportions(pose):
    """Keep the thumb shorter than the index finger, and the little finger shorter than the middle one.

    The tracer writes the finger lengths of the posed hand into each drawing, as a share of the whole hand.
    """
    drawing = (artwork.GUIDE / f"hands/{pose}.svg").read_text(encoding="utf-8")
    record = re.search(r'data-digits="([^"]+)"', drawing)
    assert record, "Trace the hand from the posed model"
    words = record[1].split()
    lengths = dict(zip(words[::2], map(float, words[1::2]), strict=True))
    assert set(lengths) == {"thumb", "index", "middle", "ring", "little"}
    assert lengths["thumb"] < 0.9 * lengths["index"]
    assert lengths["little"] < lengths["index"] < lengths["middle"]


OUTLINES = {
    *("#8F4A26", "#8A5A12", "#9C2F22", "#1F6B45", "#0B5A55", "#1F4E86", "#5A3A94", "#4A6273", "#153449"),
    *("#5E2E18", "#B8703F"),  # hair, and the fine lines on a hand
}


@pytest.mark.parametrize(
    "path", sorted(artwork.GUIDE.glob("*/*.svg")), ids=lambda path: f"{path.parent.name}/{path.stem}"
)
def test_shared_drawings_keep_one_style(path):
    """Outline every part in a darker shade of its own colour, and use only paint the PDF converter keeps."""
    source = path.read_text(encoding="utf-8")
    assert not re.search(
        r"gradient|<filter|clip-?path|<mask|opacity|dasharray|<image|<text|style=|class=", source, re.IGNORECASE
    )
    for tag in re.findall(r"<(?:path|circle|ellipse|rect)\b[^>]*>", source):
        paint = dict(re.findall(r'\s(fill|stroke|stroke-width)="([^"]+)"', tag))
        if paint.get("fill", "none") == "none" or paint.get("stroke", "none") == "none":
            continue
        assert paint["stroke"].upper() in OUTLINES, tag
        if path.parent.name != "hands":
            assert float(paint.get("stroke-width", 1)) <= 2, tag
