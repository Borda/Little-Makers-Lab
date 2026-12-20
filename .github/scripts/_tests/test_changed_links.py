"""Exercise the link selector with real Git trees and Lychee, without network access."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SELECTOR = Path(__file__).parents[1] / "changed_links.sh"


@unittest.skipUnless(shutil.which("lychee"), "Requires the Lychee CLI used by the links job")
class TestChangedLinks(unittest.TestCase):
    """Check added destinations, new uses, removals and unavailable comparison history."""

    def test_changed_links(self) -> None:
        tmp_path = Path(self.enterContext(tempfile.TemporaryDirectory()))
        subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
        (tmp_path / "lychee.toml").write_text("no_progress = true\n")
        page = tmp_path / "guide.md"
        page.write_text("[old](https://www.nasa.gov/old)\n<https://www.nasa.gov/shared>\n")
        config = tmp_path / "project.yaml"
        config.write_text("url: https://www.nasa.gov/original\n")
        subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
        base = subprocess.check_output(["git", "write-tree"], cwd=tmp_path, text=True).strip()

        def selected(revision: str) -> list[str]:
            command = ["bash", str(SELECTOR), revision, ".", "project.yaml"]
            return subprocess.check_output(command, cwd=tmp_path, text=True).splitlines()

        self.assertEqual(selected(base), [])
        page.write_text("[changed](https://www.nasa.gov/new)\n<https://www.nasa.gov/shared>\n[local](guide.md)\n")
        config.write_text("url: https://www.nasa.gov/original\nother: https://www.nasa.gov/shared\n")
        self.assertEqual(selected(base), ["https://www.nasa.gov/new", "https://www.nasa.gov/shared"])
        self.assertEqual(
            selected("0" * 40),
            ["https://www.nasa.gov/new", "https://www.nasa.gov/original", "https://www.nasa.gov/shared"],
        )

    def test_amended_push_recovers_previous_tree(self) -> None:
        """Recover the old tip from origin even when no local branch contains it."""
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        origin, runner = root / "origin", root / "runner"
        for repo in (origin, runner):
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            (repo / "lychee.toml").write_text("no_progress = true\n")
            (repo / "guide.md").write_text("<https://www.nasa.gov/existing>\n")
        subprocess.run(["git", "add", "."], cwd=origin, check=True)
        before = subprocess.check_output(["git", "write-tree"], cwd=origin, text=True).strip()
        subprocess.run(["git", "remote", "add", "origin", origin.as_uri()], cwd=runner, check=True)
        (runner / "guide.md").write_text("<https://www.nasa.gov/existing>\n<https://www.nasa.gov/added>\n")

        def select(event: str, revision: str) -> list[str]:
            return subprocess.check_output(
                ["bash", str(SELECTOR), revision, "."],
                cwd=runner,
                env={**os.environ, "GITHUB_EVENT_NAME": event},
                stderr=subprocess.PIPE,
                text=True,
            ).splitlines()

        all_links = ["https://www.nasa.gov/added", "https://www.nasa.gov/existing"]
        self.assertEqual(select("pull_request", before), all_links)
        self.assertEqual(select("push", before), ["https://www.nasa.gov/added"])
        self.assertEqual(select("push", "1" * 40), all_links)


if __name__ == "__main__":
    unittest.main()
