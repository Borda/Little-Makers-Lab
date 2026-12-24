"""Check the helpers that compose drawings, exchange hands and draw a described scene."""

import xml.etree.ElementTree as ET

import artwork
import drawing
import pytest
import storyboard
import swap_hand
import typeset_all

PICTURE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220">
  <title>Sample</title>
  <rect x="10" y="10" width="40" height="40" fill="#FFFFFF"/>
<g data-symbol="hands/pinch" transform="translate(50 30) rotate(10) scale(-0.8 0.8)">
<!-- end hands/pinch -->
</g>
</svg>
"""


def test_a_drawing_holds_current_symbols_and_honest_numbers():
    """A length keeps its line and role, and each shared symbol is filled in."""
    source = drawing.svg(
        400, 220, "Sample", [drawing.sym("hands/press", 90, 80), drawing.dim(0, 9, 50, 9, "5 cm", 25, 0)]
    )
    root = ET.fromstring(source)
    assert artwork.synced(source) == source
    assert len(next(e for e in root.iter() if e.get("data-symbol") == "hands/press")) > 0
    assert next(e for e in root.iter() if e.get("data-role") == "dimension").findtext("{*}text") == "5 cm"


def test_a_dashed_line_becomes_real_segments():
    """The PDF converter prints a dash pattern as a solid line."""
    line = drawing.path("M0 0L100 0", dash="10 5")
    assert "stroke-dasharray" not in line
    assert line.count("M") == 7


@pytest.mark.parametrize("tool", drawing.TOOLS)
def test_a_writing_hand_lies_behind_and_in_front_of_its_tool(tool):
    """The tool passes between the hand and the fingertips."""
    layers = ET.fromstring(f"<g>{drawing.write(100, 100, tool=tool)}</g>")
    assert [layer.get("data-symbol") for layer in layers] == ["hands/write", tool, "hands/write-front"]


def test_a_new_pose_keeps_the_old_place():
    """Point, turn, size and mirror stay when no option changes them."""
    result = swap_hand.swapped(PICTURE, 1, "span", {})
    hand = swap_hand.HAND.search(result)
    assert hand[1] == "span"
    assert swap_hand.read(hand[2]) == (50, 30, 10, 0.8, True)


def test_a_held_thing_lies_between_two_layers():
    """The first line of the thing goes into the hand and the fingers follow it."""
    result = swap_hand.swapped(PICTURE, 1, "grab", {"under": "3", "at": "55,30"})
    assert result.index('"hands/grab"') < result.index("<rect") < result.index('"hands/grab-front"')
    with pytest.raises(ValueError, match="under="):
        swap_hand.swapped(PICTURE, 1, "grab", {})


@pytest.mark.parametrize(
    "source", sorted((artwork.ROOT / "tools/storyboards").glob("*.yaml")), ids=lambda path: path.stem
)
def test_a_described_scene_draws_every_view(source, tmp_path, monkeypatch):
    """One description gives a picture for each step, the walkthrough and an animation."""
    monkeypatch.setattr(storyboard, "OUT", tmp_path)
    storyboard.draw(source)
    scene = storyboard.Scene(source)
    made = {path.stem.removeprefix(f"{scene.lab}-") for path in tmp_path.glob("*.svg")}
    assert made == {"walkthrough", "animated", *(step["id"] for step in scene.steps)}
    for path in tmp_path.glob("*.svg"):
        ET.parse(path)


def test_a_failed_page_is_reported_and_not_raised(monkeypatch):
    """One bad lab must not hide the result of the others."""
    monkeypatch.setattr(typeset_all.build, "render_views", None)

    def fail(*_):
        raise ValueError("Expected 1 page, got 2")

    monkeypatch.setattr(typeset_all.build, "render_lab", fail)
    job = ("paper-bridge", "cs", False)
    assert typeset_all.typeset(job) == (job, "ValueError: Expected 1 page, got 2")
