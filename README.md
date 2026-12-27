# Dataset Variable Model

A language-neutral way to name the data of a dataset and to say what it holds, so that code can ask for `Position` and know
its columns and units without looking at the file.

It builds on the [Dataset Structure Model](https://github.com/framover/dataset-structure-model) (DSM). DSM says which
entities a dataset has and where their files are. This specification adds:

- **Variables**: names for the data of an entity. A variable says which file holds it, where in the file, and what its columns
  and units are. It can be in different files for different sessions.
- **Data types**: what a value holds, whatever file it comes from: the columns that must be there, what they measure and what
  orders the rows. Types come from vocabularies, and anyone can write one.

```json
{
  "name": "Position",
  "entityType": "session",
  "dataType": "neuro.Position",
  "file": {"pattern": "nwb"},
  "adapter": "nwb",
  "pathInFile": "/processing/behavior/position",
  "columns": [{"name": "x", "from": 0}, {"name": "y", "from": 1}],
  "unit": "m"
}
```

## Contents

| Path | Holds |
|---|---|
| [schema/types.schema.json](schema/types.schema.json) | Schema of a vocabulary of data types |
| [schema/variables.schema.json](schema/variables.schema.json) | Schema of the variables of a dataset |
| [vocabularies/core.json](vocabularies/core.json) | Types that belong to no field of science, such as `TimeSeries` and `Events` |
| [docs/rules.md](docs/rules.md) | What a reader does with these documents |
| [conformance/](conformance) | Cases that a reader in any language must pass |

There is no reader here yet.

## Use the files in a reader

```sh
pip install "dataset-variable-model @ git+https://github.com/framover/dataset-variable-model"
```

```python
from dataset_variable_model import FOLDER

core = FOLDER / "vocabularies" / "core.json"
```

Pin a commit by adding `@<commit>`. Each commit has a version of its own, so pip replaces the files when the pin moves. The
version comes from Git, so install from a clone or a Git address, not from a downloaded ZIP file.

In MATLAB, clone this repository:

```matlab
addpath("path/to/dataset-variable-model/matlab")
core = fullfile(dvm.folder(), "vocabularies", "core.json");
```

## Status

A draft. The format was made from the variables of five published neuroscience datasets, and may change in any way before a
first release. `formatVersion` stays `"1"` until then.

It does not replace NWB, BIDS or other data standards: it describes files as they are.

## Check

```sh
pip install -e ".[test]"
pytest tests
```

`tests/SpecificationTest.m` checks the schemas with the MATLAB validator of DSM, which CI runs too.

## License

MIT, see [LICENSE](LICENSE).
