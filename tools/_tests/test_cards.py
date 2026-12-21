"""Exercise the real illustrated-step path, including the final size in a vector card."""

import shutil
from itertools import pairwise
from pathlib import Path

import pymupdf
import pytest
from typeset import rgb

import build

TEX_MISSING = shutil.which("xelatex") is None


def render_card(source: Path, work: Path) -> Path:
    """Build a Czech card using the same inputs as the CLI."""
    labels = build.read(build.CONTENT / "langs/cs.yaml")
    project = build.read(build.CONTENT / "project.yaml")
    project["name"] = labels["book_name"]
    work.mkdir()
    return build.render_lab(source, work, "cs", labels, project, False)


@pytest.fixture
def card(tmp_path: Path) -> Path:
    """Copy the pilot, leaving the author's original drawings untouched."""
    return shutil.copytree(build.LABS / "ruler-seesaw", tmp_path / "pilot")


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_english_overflow_card_has_room_for_font_variation(tmp_path: Path) -> None:
    """Keep the challenges and footer on the opening when typesetting takes five extra points."""
    source = shutil.copytree(build.LABS / "overflow-cup", tmp_path / "overflow-cup")
    layout = source / "layout.tex"
    layout.write_text("\\enlargethispage{-5pt}\n" + layout.read_text(encoding="utf-8"), encoding="utf-8")
    labels = build.read(build.CONTENT / "langs/en.yaml")
    project = build.read(build.CONTENT / "project.yaml")
    project["name"] = labels["book_name"]
    work = tmp_path / "out"
    work.mkdir()
    with pymupdf.open(build.render_lab(source, work, "en", labels, project, False)) as doc:
        assert len(doc) == 2
        prompt = build.read(source / "langs/en.yaml")["challenges"][-1]
        last_line = doc[0].search_for(prompt)[-1]
        footer = doc[0].search_for(project["credit"])[0]
        assert any(
            rule["rect"].width > 450
            and last_line.y1 < rule["rect"].y0 < footer.y0
            and rule["color"] == pytest.approx(rgb("gold"), abs=0.001)
            for rule in doc[0].get_drawings()
        )
        assert doc[1].search_for("Build step by step")


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_negative_temperature_preserves_minus(tmp_path: Path) -> None:
    """Keep the sign on negative readings even with fonts that lack a Unicode minus."""
    with pymupdf.open(render_card(build.LABS / "negative-bridge", tmp_path / "out")) as doc:
        text = "".join(doc[0].get_text().split())
        assert "−1až−5" in text


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_walkthrough_prints_next_to_steps(card: Path, tmp_path: Path) -> None:
    """Check that the new visual actually appears between supplies and the trial, at a readable scale."""
    (card / "drawings/walkthrough.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="400" height="280" viewBox="0 0 400 280">'
        '<rect x="10" y="10" width="380" height="260" fill="#912f88"/>'
        '<text x="100" y="140" font-size="30">24</text></svg>',
        encoding="utf-8",
    )
    with pymupdf.open(render_card(card, tmp_path / "out")) as doc:
        assert len(doc) == 1
        page = doc[0]
        assert not page.get_image_info()
        (box,) = [
            p["rect"] for p in page.get_drawings() if p["fill"] == pytest.approx((145 / 255, 47 / 255, 136 / 255))
        ]
        assert box.width * 30 / 380 >= 13
        assert page.search_for("Materiál")[0].y1 < box.y0 < box.y1 < page.search_for("Vyzkoušej")[0].y0


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_older_card_without_walkthrough_keeps_comparison(card: Path, tmp_path: Path) -> None:
    """An existing self-explanatory comparison can stand on its own for older readers."""
    (card / "drawings/walkthrough.svg").unlink(missing_ok=True)
    with pymupdf.open(render_card(card, tmp_path / "out")) as doc:
        assert len(doc) == 1
        assert doc[0].search_for("Houpačka z pravítka")
        assert doc[0].search_for("Pochop")
        assert (tmp_path / "out/pilot/out/comparison.pdf").is_file()


def test_young_card_requires_picture_sequence(card: Path, tmp_path: Path) -> None:
    """A six-year-old inside a wider age range still needs the picture-led route."""
    (card / "drawings/walkthrough.svg").unlink(missing_ok=True)
    meta = card / "meta.yaml"
    meta.write_text(meta.read_text(encoding="utf-8").replace("7–12", "6–12"), encoding="utf-8")
    with pytest.raises(SystemExit, match="walkthrough.svg"):
        render_card(card, tmp_path / "out")


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_construction_route(tmp_path: Path) -> None:
    """A child can reach the illustrated stages and street template and return to the trial."""
    source = build.LABS / "cardboard-snowplough"
    with pymupdf.open(render_card(source, tmp_path / "out")) as doc:
        assert len(doc) == 3
        assert doc.get_toc()[1:] == [[2, "Stavba krok za krokem", 2], [2, "Sněhová služba", 3]]
        for sheet in (1, 2):
            assert any(link.get("page") == sheet for link in doc[0].get_links())
            assert any(link.get("page") == 0 and link["from"].y0 > 35 for link in doc[sheet].get_links())
        assert not doc[2].get_image_info()
        page = doc[1]
        assert not page.get_image_info()
        for heading, _ in build.read(source / "langs/cs.yaml")["construction"]:
            assert page.search_for(heading)
        assert (
            len({d["rect"].y0 // 170 for d in page.get_drawings() if d["rect"].x1 < 300 and d["rect"].width > 45}) >= 4
        )


def test_box_roles_have_distinct_fills() -> None:
    """A tip, surprise or safety notice must retain its own colour even after palette edits."""
    colors = build.read(Path("templates/style.yaml"))["colors"]
    roles = [
        "tip",
        "surprise",
        "time",
        "sky",
        "mist",
        "sun",
        "mint",
        "peach",
        "symptom",
        "remedy",
        "check",
        "observe",
        "explain",
        "everyday",
        "starter",
        "skill",
    ]
    fills = [colors[role] for role in roles]
    assert len(set(fills)) == len(roles)


def test_missing_stage_blocks_construction(tmp_path: Path) -> None:
    """A guide cannot silently lose the axle bearing operation."""
    source = shutil.copytree(build.LABS / "water-wheel", tmp_path / "wheel")
    (source / "drawings/build-3.svg").unlink()
    with pytest.raises(SystemExit, match=r"build-3\.svg"):
        render_card(source, tmp_path / "out")


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
@pytest.mark.parametrize(
    "add_cutout", [pytest.param(False, id="conversion-only"), pytest.param(True, id="conversion-with-cutout")]
)
def test_reuse_keeps_base_construction_and_extension(tmp_path: Path, add_cutout: bool) -> None:
    """The optional conversion must leave the standalone instructions accessible in both directions."""
    source = build.LABS / "rocking-axle"
    meta = build.read(source / "meta.yaml")
    donor = build.LABS / meta["reuse"]
    original = build.read(donor / "dimensions.yaml")
    reuse = build.read(source / "dimensions.yaml")["reuse"]
    assert reuse["deck"] == [original[key] for key in ("length", "width", "board")]
    for dimension in ("axle_length", "axle_diameter", "straw_inner", "inset", "wheel_diameter"):
        assert reuse[dimension] == original[dimension]
    if add_cutout:
        source = shutil.copytree(source, tmp_path / "conversion")
        shutil.copyfile(donor / "drawings/craft.svg", source / "drawings/craft.svg")
        with (source / "meta.yaml").open("a", encoding="utf-8") as lab:
            lab.write("\ncraft: drawings/craft.svg\n")
        with (source / "langs/cs.yaml").open("a", encoding="utf-8") as translation:
            translation.write("\ncraft_link: Šablona\ncraft_title: Kapota\ncraft_hint: Přehni papír.\n")
    with pymupdf.open(render_card(source, tmp_path / "out")) as doc:
        assert len(doc) == (4 if add_cutout else 3)
        assert [row[2] for row in doc.get_toc()] == list(range(1, len(doc) + 1))
        assert doc[2].search_for(build.read(donor / "langs/cs.yaml")["title"])
        assert doc[1].search_for("Překvapení")
        assert doc[1].search_for("Tip")
        routes = [{1, 2}, {0, 2}, {0}]
        if add_cutout:
            extension = doc[0].search_for("Vylepšení")[-1]
            cutout = doc[0].search_for("Šablona")[-1]
            assert cutout.x0 - extension.x1 >= 4
            assert sum(link["from"].intersects(cutout) for link in doc[0].get_links()) == 1
            routes[0].add(3)
            routes[1].add(3)
            routes.append({0})
        for page, targets in zip(doc, routes, strict=True):
            assert {link["page"] for link in page.get_links() if link["kind"] == pymupdf.LINK_GOTO} == targets


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_optional_cutout(tmp_path: Path) -> None:
    """Keep the original picture guide and add a linked full-size printable sheet."""
    source = build.LABS / "paper-helicopter"
    path = render_card(source, tmp_path / "work")
    with pymupdf.open(path) as guide, pymupdf.open(path.with_stem("paper-helicopter-template")) as sheet:
        assert len(sheet) == 1
        assert len(guide) == 3
        assert guide.get_toc()[1:] == [
            [2, build.read(build.CONTENT / "langs/cs.yaml")["construction_title"], 2],
            [2, build.read(source / "langs/cs.yaml")["craft_title"], 3],
        ]
        for page, targets in zip(guide, ({1, 2}, {0}, {0}), strict=True):
            assert {link["page"] for link in page.get_links() if link["kind"] == pymupdf.LINK_GOTO} == targets
        for page in [sheet[0], guide[-1]]:
            assert "100 %" in page.get_text()
            assert any(
                (r["rect"].width, r["rect"].height) == pytest.approx((50 * 72 / 25.4,) * 2, abs=0.1)
                for r in page.get_drawings()
            )


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
@pytest.mark.parametrize(
    ("slug", "index", "word", "target"),
    [
        pytest.param("black-white-spinner", 0, "šablona", 2, id="disc-supply"),
        pytest.param("black-white-spinner", 0, "šablony", 2, id="disc-cutting"),
        pytest.param("paper-flexagon", 0, "šablona", 2, id="strip-supply"),
        pytest.param("paper-flexagon", 1, "šablony", 2, id="strip-construction"),
    ],
)
def test_card_template_mentions(tmp_path: Path, slug: str, index: int, word: str, target: int) -> None:
    """Make the supply and cutting instructions link directly to the full-size sheet."""
    with pymupdf.open(render_card(build.LABS / slug, tmp_path / "work")) as guide:
        page = guide[index]
        (bounds,) = page.search_for(word)
        assert any(link.get("page") == target and link["from"].intersects(bounds) for link in page.get_links())


@pytest.mark.skipif(TEX_MISSING, reason="Rendering the full guide requires XeLaTeX")
def test_car_keeps_both_print_routes(tmp_path: Path) -> None:
    """The cab must not redirect a child looking for the chassis and wheels."""
    source = build.LABS / "rubber-band-car"
    path = render_card(source, tmp_path / "work")
    dims = build.read(source / "dimensions.yaml")
    with pymupdf.open(path) as guide, pymupdf.open(path.with_stem("rubber-band-car-template")) as sheets:
        assert len(sheets) == 2
        assert guide[0].search_for(f"01 / {len(guide):02}")
        assert any(link.get("page") == len(guide) - 1 for link in guide[5].get_links())
        for offset, label in enumerate(["Šablona", "Auto"]):
            target = len(guide) - 2 + offset
            (rect,) = guide[0].search_for(label, clip=(196, 801, 289, 827))
            assert any(link.get("page") == target and link["from"].intersects(rect) for link in guide[0].get_links())
            assert any(link.get("page") == 0 for link in guide[target].get_links())
            assert not sheets[offset].get_image_info()
            expected = (
                (dims["length"], dims["width"])
                if offset == 0
                else (dims["body_width"], dims["body_profile"][4][0] - dims["body_profile"][3][0])
            )
            assert any(
                (r["rect"].width, r["rect"].height) == pytest.approx(tuple(v * 72 / 2.54 for v in expected), abs=0.1)
                for r in sheets[offset].get_drawings()
            )


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_flexagon_folds_print_with_gaps(tmp_path: Path) -> None:
    """Distinguish every internal fold from the solid cutting outline on the printed strip."""
    with pymupdf.open(render_card(build.LABS / "paper-flexagon", tmp_path / "out")) as guide:
        # Sample along each 28 mm diagonal at 10 pixels per mm, away from the outer edges.
        sheet = guide[-1].get_pixmap(dpi=254, colorspace=pymupdf.csGRAY)
        for index in range(9):
            start = 420 + 140 * index
            ink = []
            for offset in range(10, 131):
                y = 767.5 + 242.5 * (offset / 140 if index % 2 == 0 else 1 - offset / 140)
                ink.append(sheet.pixel(start + offset, round(y))[0] < 180)
            assert sum(a != b for a, b in pairwise(ink)) >= 6, index


@pytest.fixture
def long_build(tmp_path: Path) -> Path:
    """Add a second group of illustrated steps to a card with a printable sheet."""
    source = shutil.copytree(build.LABS / "cardboard-snowplough", tmp_path / "long-build")
    path = source / "langs/cs.yaml"
    extra = "".join(f"  - [Kontrola {i}, Zkontroluj značku {i}.]\n" for i in range(5, 9))
    path.write_text(path.read_text(encoding="utf-8").replace("craft_title:", extra + "craft_title:"), encoding="utf-8")
    drawings = source / "drawings"
    for i in range(5, 9):
        shutil.copyfile(drawings / f"build-{i - 4}.svg", drawings / f"build-{i}.svg")
    return source


@pytest.mark.skipif(TEX_MISSING, reason="Rendering a real card requires XeLaTeX")
def test_long_build_links_every_stage_and_cutout(long_build: Path, tmp_path: Path) -> None:
    """Check numbering, two-way navigation and the final sheet after a second construction page."""
    with pymupdf.open(render_card(long_build, tmp_path / "out")) as doc:
        assert len(doc) == 4
        assert doc.get_toc()[1:] == [
            [2, "Stavba krok za krokem 1/2", 2],
            [2, "Stavba krok za krokem 2/2", 3],
            [2, "Sněhová služba", 4],
        ]
        assert doc[2].search_for("5. Kontrola 5") and doc[2].search_for("8. Kontrola 8")
        assert {1, 3} <= {link.get("page") for link in doc[0].get_links()}
        destinations = {
            (i, label): link.get("page")
            for i in (1, 2)
            for label in ("Zpět k pokusu", "Další kroky", "Předchozí kroky")
            for bounds in doc[i].search_for(label)
            for link in doc[i].get_links()
            if link["from"].intersects(bounds)
        }
        assert destinations == {
            (1, "Zpět k pokusu"): 0,
            (1, "Další kroky"): 2,
            (2, "Předchozí kroky"): 1,
            (2, "Zpět k pokusu"): 0,
        }
