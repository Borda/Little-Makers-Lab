"""Check the workflow that builds and publishes the book and its website."""

from build import ROOT, read


def test_pages_and_book_publication_are_independent() -> None:
    """Keep production Pages independent of book assembly and release writes."""
    workflow = read(ROOT / ".github/workflows/build-book.yaml")
    jobs = workflow["jobs"]
    writers = [name for name, job in jobs.items() if job.get("permissions", {}).get("contents") == "write"]
    assert writers == ["publish-books"]
    publisher = jobs["publish-books"]
    assert publisher["needs"] == "assemble"
    publish = publisher["steps"][-1]
    assert publish["run"] == "python3 .github/scripts/publish_books.py build/artifacts"
    assert publish["env"]["PYTHONPATH"] == "tools"
    assert (ROOT / ".github/scripts/publish_books.py").is_file()
    assert jobs["docs"]["needs"] == ["vector", "illustrated"]
    assert jobs["preview"]["needs"] == "assemble"
    assert jobs["preview"]["steps"] == jobs["docs"]["steps"]
    assert jobs["docs"]["if"] == jobs["deploy"]["if"] == publisher["if"]
    assert jobs["deploy"]["needs"] == "docs"
    assert publisher["if"] == (
        "github.event_name == 'push' && github.ref == 'refs/heads/main' && "
        "github.repository == 'Borda/Little-Makers-Lab'"
    )
    assert workflow["concurrency"]["cancel-in-progress"] == "${{ github.event_name != 'push' }}"
