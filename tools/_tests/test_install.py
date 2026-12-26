"""Check the package plans for a clean authoring setup and the optional SVG editor."""

import subprocess
from pathlib import Path

import pytest

from build import ROOT


def preview(tmp_path: Path, platform: str, profile: str = "") -> list[str]:
    """Preview installation with no tools or macOS app bundles already installed."""
    installer = (ROOT / "tools/install.sh").read_text(encoding="utf-8")
    # Isolate application probes from any actual software on the developer's Mac.
    script = """
        uname() { echo "$PLATFORM"; }
        id() { echo 0; }
        brew() { exit 1; }
        PATH="$HOME"
    """ + installer.replace("/Applications/", "./Applications/")
    apt = tmp_path / "apt-get"
    apt.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    apt.chmod(0o755)
    output = subprocess.check_output(
        ["/bin/sh"],
        input=script.encode(),
        cwd=tmp_path,
        env={"PLATFORM": platform, "HOME": str(tmp_path), "INSTALL_PROFILE": profile, "DRY_RUN": "1"},
        timeout=30,
    )
    return output.decode().splitlines()


@pytest.mark.parametrize("platform", ["Darwin", "Linux"])
def test_default_omits_editor(tmp_path: Path, platform: str) -> None:
    """Keep illustrated builds and development tools in the default install."""
    plan = preview(tmp_path, platform)
    assert "inkscape" not in " ".join(plan)
    assert "blender" in " ".join(plan)
    assert plan[-1].endswith("--group test --group docs --group lint")


@pytest.mark.parametrize("platform", ["Darwin", "Linux"])
def test_test_profile_installs_website_imports(tmp_path: Path, platform: str) -> None:
    """The website tests import MkDocs, which a small test environment lacked in CI."""
    assert preview(tmp_path, platform, "test")[-1].endswith("--group test --group docs")


@pytest.mark.parametrize("profile", ["full", "illustrated"])
def test_linux_blender_gets_numpy(tmp_path: Path, profile: str) -> None:
    """Every illustrated chapter failed in CI because the Ubuntu Blender package leaves NumPy out."""
    packages = next(line for line in preview(tmp_path, "Linux", profile) if "blender" in line).split()
    assert "python3-numpy" in packages


@pytest.mark.parametrize(
    ("platform", "commands"),
    [
        pytest.param("Darwin", ["brew install --cask inkscape"], id="homebrew"),
        pytest.param("Linux", ["apt-get update", "apt-get install -y --no-install-recommends inkscape"], id="apt"),
    ],
)
def test_editor_installs_only_inkscape(tmp_path: Path, platform: str, commands: list[str]) -> None:
    """Install the editor independently of Python and the publishing tools."""
    (tmp_path / ".venv").mkdir()
    assert preview(tmp_path, platform, "editor") == commands
