"""Protect selective render reuse when several toys share the same room."""

import json
import os
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import pymupdf
import pytest

import build


@pytest.mark.parametrize(
    ("module", "imports", "refresh"),
    [
        pytest.param("playroom", "from playroom import floorboards", True, id="floor-model-refreshes"),
        pytest.param("liquids", "from liquids import liquid", True, id="water-material-refreshes"),
        pytest.param("garden", "from garden import picnic_table", True, id="outdoor-scene-refreshes"),
        pytest.param("basin", "from basin import molded_basin", True, id="plastic-container-refreshes"),
        pytest.param("geometry", "from geometry import mesh_bounds", True, id="shared-geometry-refreshes"),
        pytest.param("geometry", "from studio import box", False, id="unrelated-model-reuses-pictures"),
        pytest.param("craft", "from studio import box", True, id="body-print-changes"),
        pytest.param("staging", "from studio import box", True, id="framing-refreshes-every-lab"),
        pytest.param("playroom", "from studio import box", False, id="unrelated-scene-reuses-pictures"),
    ],
)
def test_shared_room_change(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, module: str, imports: str, refresh: bool
) -> None:
    """Changing the environment should refresh only models drawn in that environment."""
    monkeypatch.setattr(build, "ROOT", tmp_path)
    monkeypatch.setattr(build, "MODELS", tmp_path / "models")
    source = tmp_path / "sample-toy"
    (source / "scripts").mkdir(parents=True)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools/studio.py").touch()
    (tmp_path / "tools/staging.py").touch()
    (source / "dimensions.yaml").touch()
    (source / "meta.yaml").write_text("model: sample-toy\n", encoding="utf-8")
    (source / "scripts/sample_toy.py").write_text(imports + "\n", encoding="utf-8")
    shared = tmp_path / "tools" / f"{module}.py"
    if module == "craft":
        (source / "meta.yaml").write_text("model: sample-toy\ncraft: drawings/generated/body.svg\n", encoding="utf-8")
        (source / "drawings").mkdir()
        shared = source / "drawings/craft.svg"
    shared.touch()
    monkeypatch.setattr(build, "blender_version", lambda: "Blender 5.0")
    target = build.MODELS / source.name
    target.mkdir(parents=True)
    (target / "lab.png").write_bytes(b"cached")
    (target / "render.json").write_text(
        json.dumps({"inputs": build.render_fingerprint(source), "lab.png": sha256(b"cached").hexdigest()})
    )
    shared.write_text("# changed", encoding="utf-8")
    os.utime(shared, (1, 1))
    with patch.object(build, "build_model", autospec=True) as blender:
        assert build.render_views(source) == target
        assert blender.call_count == int(refresh)


def test_render_cache(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A fresh checkout reuses PNGs without a blend file and refreshes missing or damaged views."""
    monkeypatch.setattr(build, "MODELS", tmp_path)
    monkeypatch.setattr(build, "ROOT", tmp_path)
    monkeypatch.setattr(build, "blender_version", lambda: "Blender 5.0")
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools/studio.py").touch()
    (tmp_path / "tools/staging.py").touch()
    source = tmp_path / "labs/sample-toy"
    (source / "scripts").mkdir(parents=True)
    (source / "scripts/sample_toy.py").touch()
    (source / "dimensions.yaml").write_text("width: 2")
    meta = source / "meta.yaml"
    meta.write_text("model: sample-toy\nviews: {}")
    calls = []

    def fake_blender(folder: Path, *options: str) -> None:
        calls.append(options)
        if len(calls) == 6:
            (source / "dimensions.yaml").write_text("width: 3")
        out = folder / "out"
        (out / "model.blend").write_bytes(b"scene")
        image = pymupdf.Pixmap(pymupdf.csRGB, (0, 0, 4, 4), False)
        image.clear_with(255)
        image.save(str(out / "lab.png"))
        if "--preview" in options:
            image.save(str(out / "preview.png"))

    monkeypatch.setattr(build, "run_blender", fake_blender)
    target = build.render_views(source)
    assert "--preview" not in calls[0]
    assert not (target / "preview.png").exists()
    (target / "model.blend").unlink()
    meta.write_text("model: sample-toy\nviews: {}\nversion: v1.1")
    build.render_views(source)
    assert len(calls) == 1
    build.render_views(source, preview=True)
    assert len(calls) == 2 and "--preview" in calls[-1]
    build.render_views(source, preview=True)
    assert len(calls) == 2
    (target / "lab.png").write_bytes(b"corrupt")
    build.render_views(source)
    assert len(calls) == 3
    build.render_views(source, preview=True)
    assert len(calls) == 4
    monkeypatch.setattr(build, "blender_version", lambda: "Blender 5.1")
    build.render_views(source)
    assert len(calls) == 5
    with pytest.raises(SystemExit, match="changed during rendering"):
        build.build_model(source, render=True)
    build.render_views(source)
    assert len(calls) == 7


def test_print_texture_version(monkeypatch: pytest.MonkeyPatch) -> None:
    """Changing the rasterizer invalidates generated textures only."""
    monkeypatch.setattr(build, "blender_version", lambda: "Blender 5.0")
    car = build.LABS / "rubber-band-car"
    bridge = build.LABS / "paper-bridge"
    car_key = build.render_fingerprint(car)
    bridge_key = build.render_fingerprint(bridge)
    monkeypatch.setattr(pymupdf, "version", ("changed", "changed", None))
    assert car_key != build.render_fingerprint(car)
    assert bridge_key == build.render_fingerprint(bridge)


def test_cover_selection() -> None:
    """Preserve chapter order after editorial picks, including the default six slots."""
    labs = list("abcdefgh")
    assert build.cover_labs(labs, ["g", "c"]) == list("gcabde")
    assert build.cover_labs(labs, list("gbcad")) == list("gbcad")
    with pytest.raises(ValueError, match="Unknown cover"):
        build.cover_labs(labs, ["x"])


def test_second_language_never_starts_blender(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("REUSE_RENDERS", "1")
    monkeypatch.setattr(build, "MODELS", tmp_path)
    with patch.object(build, "build_model", autospec=True) as blender:
        with pytest.raises(SystemExit, match="rubber-band-car"):
            build.render_views(build.LABS / "rubber-band-car", preview=True)
        blender.assert_not_called()


@pytest.mark.parametrize(
    ("item", "expected"),
    [
        pytest.param("✂️ Nůžky, 📏 pravítko, ✏️ tužka, 🛀 ručník", ["pencil", "ruler", "scissors", "towel"], id="list"),
        pytest.param("⚖️ Kuchyňská váha", [], id="measuring-but-no-ruler"),
        pytest.param("✂️ Nůžky pro dospělého a ✏️ tužka", ["pencil"], id="adult-tool-left-out"),
    ],
)
def test_supply_props(tmp_path: Path, item: str, expected: list) -> None:
    """Only tools that the child uses and the renderer can draw reach the picture."""
    (tmp_path / "langs").mkdir()
    (tmp_path / "langs/cs.yaml").write_text(f"materials: []\ntools:\n  - item: '{item}'\n", encoding="utf-8")
    assert build.supply_props(tmp_path) == expected


@pytest.mark.parametrize(
    ("edited", "refresh"),
    [
        pytest.param("tools:\n  - item: '✏️ Tužka'\n    detail: měkká\n", False, id="wording-reuses-pictures"),
        pytest.param("tools:\n  - item: '📏 Pravítko'\n", True, id="new-tool-refreshes"),
    ],
)
def test_supply_change(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, edited: str, refresh: bool) -> None:
    """A render shows the lab's tools, so a changed tool must redraw it while other wording must not."""
    monkeypatch.setattr(build, "ROOT", tmp_path)
    monkeypatch.setattr(build, "blender_version", lambda: "Blender 5.0")
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools/studio.py").touch()
    (tmp_path / "tools/staging.py").touch()
    (tmp_path / "tools/props.py").touch()
    source = tmp_path / "sample-toy"
    for folder in ("scripts", "langs"):
        (source / folder).mkdir(parents=True)
    (source / "dimensions.yaml").touch()
    (source / "meta.yaml").write_text("model: sample-toy\n", encoding="utf-8")
    (source / "langs/cs.yaml").write_text("tools:\n  - item: '✏️ Tužka'\n", encoding="utf-8")
    before = build.render_fingerprint(source)
    (source / "langs/cs.yaml").write_text(edited, encoding="utf-8")
    assert (build.render_fingerprint(source) != before) is refresh
    before = build.render_fingerprint(source)
    (tmp_path / "tools/props.py").write_text("# reshaped tool", encoding="utf-8")
    assert build.render_fingerprint(source) != before
