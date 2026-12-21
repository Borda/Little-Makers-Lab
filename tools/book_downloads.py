"""Define stable PDF names and links shared by the website and the publisher.

Purpose: Keep public download links aligned with published filenames.
Scope: Resolve release tags and PDF names for a language.
Usage: Call book_urls with an enabled language code.
Outputs: Return the illustrated, vector and compact download URLs.
Failure: Callers validate language codes against the edition list.
Used by: MkDocs and the GitHub Actions book publisher.
"""

REPOSITORY = "Borda/Little-Makers-Lab"


def release_tag(language: str) -> str:
    """Return the rolling release tag for a language."""
    return f"published-{language}"


def asset_names(language: str) -> dict[str, str]:
    """Return the public filenames for all book variants."""
    stem = f"little-makers-lab-{language}"
    return {"illustrated": f"{stem}.pdf", "vector": f"{stem}-vector.pdf", "compact": f"{stem}-compact.pdf"}


def book_urls(language: str) -> dict[str, str]:
    """Return full public download URLs keyed by illustrated, vector and compact edition."""
    base = f"https://github.com/{REPOSITORY}/releases/download/{release_tag(language)}"
    return {edition: f"{base}/{name}" for edition, name in asset_names(language).items()}
