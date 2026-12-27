"""The files of the specification, for readers in Python: FOLDER holds schema, vocabularies and conformance."""

from pathlib import Path

_here = Path(__file__).resolve().parent
# An installed package holds the files itself; an editable install finds them at the root of the repository.
FOLDER = _here if (_here / "schema").is_dir() else _here.parents[1]
