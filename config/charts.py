"""Keep each Streamlit analysis and its charts in a separate directory."""

from pathlib import Path
from contextlib import contextmanager
from tempfile import TemporaryDirectory
from typing import Iterator


@contextmanager
def prepare_workspace(root: str, data: memoryview) -> Iterator[Path]:
    Path(root).mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="analysis-", dir=root) as directory:
        workspace = Path(directory).resolve()
        (workspace / "data.csv").write_bytes(data)
        yield workspace


def list_charts(workspace: Path) -> list[Path]:
    return sorted(
        path for path in workspace.iterdir()
        if path.suffix.lower() == ".png" and not path.is_symlink() and path.is_file()
    )
