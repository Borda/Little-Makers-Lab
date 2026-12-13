"""Protect selective render reuse when several toys share the same room."""

import os
from pathlib import Path
from unittest.mock import patch

import pytest

import build


@pytest.mark.parametrize(
    ("module", "imports", "refresh"),
    [
        pytest.param("playroom", "from playroom import floorboards", True, id="floor-model-refreshes"),
        pytest.param("liquids", "from liquids import liquid", True, id="water-material-refreshes"),
        pytest.param("garden", "from garden import picnic_table", True, id="outdoor-scene-refreshes"),
        pytest.param("basin", "from basin import molded_basin", True, id="plastic-container-refreshes"),
        pytest.param("craft", "from studio import box", True, id="body-print-changes"),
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
    (source / "dimensions.yaml").touch()
    (source / "meta.yaml").write_text("model: sample-toy\n", encoding="utf-8")
    (source / "scripts/sample_toy.py").write_text(imports + "\n", encoding="utf-8")
    shared = tmp_path / "tools" / f"{module}.py"
    if module == "craft":
        (source / "meta.yaml").write_text("model: sample-toy\ncraft: drawings/generated/body.svg\n", encoding="utf-8")
        (source / "drawings").mkdir()
        shared = source / "drawings/craft.svg"
    target = build.MODELS / source.name
    target.mkdir(parents=True)
    for name in ("model.blend", "lab.png", "preview.png"):
        (target / name).touch()
    shared.touch()
    newest = (target / "preview.png").stat().st_mtime + 10
    os.utime(shared, (newest, newest))
    with patch.object(build, "build_model", autospec=True) as blender:
        assert build.render_views(source) == target
        assert blender.call_count == int(refresh)
