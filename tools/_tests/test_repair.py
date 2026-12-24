"""Check the repairs that run without judgement."""

import pytest
import repair


def test_dashes_become_real_segments_that_keep_both_ends():
    """The PDF converter prints a dash pattern as a solid line, which reads as a cut."""
    fixed = repair.drawing('<path d="M0 0H100" stroke="#153449" stroke-dasharray="10 5"/>')
    assert "stroke-dasharray" not in fixed
    assert fixed.count("M") == 7
    assert "M0.00 0.00" in fixed
    assert "L100.00 0.00" in fixed


def test_a_filled_shape_keeps_its_fill_under_the_dashes():
    """A dashed outline must not lose the surface it surrounds."""
    fixed = repair.drawing(
        '<rect x="0" y="0" width="20" height="20" fill="#FFFFFF" stroke="#153449" stroke-dasharray="4"/>'
    )
    assert '<rect x="0" y="0" width="20" height="20" fill="#FFFFFF" stroke="none"/>' in fixed


def test_an_arc_is_named_and_left_alone(capsys):
    """A stroke that cannot be followed exactly needs a person."""
    source = '<path d="M0 0A5 5 0 0 1 10 0" stroke-dasharray="2 2"/>'
    assert repair.drawing(source, "lab/arc.svg") == source
    assert "SKIP lab/arc.svg" in capsys.readouterr().out


def test_labels_get_the_printed_font_once():
    """A second run changes nothing."""
    once = repair.drawing('<text x="1" font-family="Arial">5 cm</text>')
    assert 'font-family="Noto Sans, sans-serif"' in once
    assert "Arial" not in once
    assert repair.drawing(once) == once


def test_a_supply_picture_changes_in_every_language():
    """The Czech word decides and each translation follows at the same place."""
    texts = {
        "cs": "materials:\n  - item: 🧰 1 mince a 📏 pravítko",
        "en": "materials:\n  - item: 🧰 1 coin and 📏 ruler",
    }
    fixed = repair.pictures(texts)
    assert fixed["cs"].endswith("🪙 1 mince a 📏 pravítko")
    assert fixed["en"].endswith("🪙 1 coin and 📏 ruler")


def test_lists_of_different_length_stop_the_repair():
    """A picture must never move to another item."""
    with pytest.raises(ValueError, match="length"):
        repair.pictures({"cs": "  - item: 🪙 1 mince", "en": ""})
