# dataset-variable-model

The specification of data types and variables. [README.md](README.md) says what it is, [docs/rules.md](docs/rules.md)
what a reader must do.

- A rule gets a case in `conformance/` before it gets code in a reader. Change the schema, the rule and the case together.
- A field enters a schema only when a reader uses it.
- Nothing in a schema or a case may work in only one language. The schemas are JSON Schema draft-07 with the keywords that
  the MATLAB validator of the Dataset Structure Model knows; `tests/SpecificationTest.m` checks this in MATLAB.
- `vocabularies/core.json` holds types that belong to no field of science. Types of a field go in a vocabulary of their own.
- Where files are and how entities are identified belongs in the Dataset Structure Model, not here.

Check: `pip install -e ".[test]" && pytest tests`
