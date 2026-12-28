"""Check the course, optionally comparing it with a site export or running all cells."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
CORE, MIGRATION = "0.12.1", "0.7.3"
INSTALL = f'%pip install -q "asqueel[migration]=={CORE}" "asqueel-migration=={MIGRATION}"'


def check(number, readme, downloads, execute, preinstalled):
    path = ROOT / f"lesson-{number:02}.ipynb"
    if downloads and path.read_bytes() != (downloads / path.name).read_bytes():
        raise ValueError(f"{path.name} differs from the site export")
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    assert book.metadata.asqueel == dict(version=CORE, migration=MIGRATION, lesson=number)
    assert book.metadata.kernelspec.name == "python3"
    cells = [c for c in book.cells if c.cell_type == "code"]
    assert cells[0].source.strip() == INSTALL
    assert all(not c.outputs and c.execution_count is None for c in cells)
    link = f"https://colab.research.google.com/github/asqueel-org/asqueel-notebooks/blob/main/{path.name}"
    row, = [line for line in readme.splitlines() if link in line]
    title = book.cells[0].source.splitlines()[0].removeprefix("# ")
    assert f"| {number}. {title} |" in row, row
    lesson = row.split("[Lesson](")[1].split(")")[0]
    assert f"[Watch lesson {number}]({lesson})" in book.cells[0].source
    if execute:
        # A failed %pip magic can leave a previous version installed.
        verify = nbformat.v4.new_code_cell(
            "import asqueel\n"
            f"assert asqueel.__version__ == '{CORE}'\n"
            "print(asqueel.__version__, asqueel.__file__)\n"
            "from importlib.metadata import version as _installed\n"
            f"assert _installed('asqueel') == '{CORE}'\n"
            f"assert _installed('asqueel-migration') == '{MIGRATION}'"
        )
        book.cells.insert(book.cells.index(cells[0]) + 1, verify)
        if preinstalled:
            book.cells.remove(cells[0])
        with TemporaryDirectory() as work:
            NotebookClient(book, kernel_name="python3", timeout=180,
                           resources={"metadata": {"path": work}}).execute()
        print(verify.outputs[0].text.strip(), flush=True)
        assert "Lesson checks passed." in "".join(o.get("text", "") for o in cells[-1].outputs)
    print(f"{path.name} OK ({len(cells)} code cells)", flush=True)
    return len(cells)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--downloads", type=Path)
    parser.add_argument("--preinstalled", action="store_true")
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    readme = (ROOT / "README.md").read_text()
    assert CORE in readme and MIGRATION in readme
    assert len(list(ROOT.glob("lesson-*.ipynb"))) == 10
    print(sum(check(n, readme, args.downloads, args.execute, args.preinstalled) for n in range(1, 11)), "code cells")
