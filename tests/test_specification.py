"""Checks the schemas, the core vocabulary and the test cases against each other. Readers run the cases themselves."""

import json
from pathlib import Path

import pytest
from jsonschema import Draft7Validator

ROOT = Path(__file__).parents[1]
# The keywords that the MATLAB validator of the Dataset Structure Model implements.
KEYWORDS = set(
    "$schema $id $ref type required properties additionalProperties propertyNames minProperties items minItems "
    "uniqueItems enum const pattern minimum maximum default examples allOf anyOf oneOf not if then else definitions "
    "title description".split()
)


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


SCHEMAS = {name: read(f"schema/{name}.schema.json") for name in ("types", "variables")}
DOCUMENTS = read("conformance/documents.json")["cases"]
TYPES = read("conformance/types.json")
PATHS = read("conformance/paths.json")["cases"]
CORE = read("vocabularies/core.json")


def is_valid(document, schema):
    return Draft7Validator(SCHEMAS[schema]).is_valid(document)


def subschemas(schema):
    yield schema
    for key, value in schema.items():
        if key in ("properties", "definitions"):
            children = value.values()
        elif key in ("allOf", "anyOf", "oneOf"):
            children = value
        elif key in ("items", "additionalProperties", "propertyNames", "not", "if", "then", "else"):
            children = [value]
        else:
            continue
        for child in children:
            if isinstance(child, dict):
                yield from subschemas(child)


@pytest.mark.parametrize("name", SCHEMAS)
def test_schema_can_be_read_in_every_language(name):
    Draft7Validator.check_schema(SCHEMAS[name])
    for schema in subschemas(SCHEMAS[name]):
        assert set(schema) <= KEYWORDS
        assert schema.get("$ref", "#/definitions/").startswith("#/definitions/")


@pytest.mark.parametrize("case", DOCUMENTS, ids=lambda case: case["name"])
def test_document(case):
    assert is_valid(case["document"], case["schema"]) == case["valid"]


def test_vocabularies_are_valid():
    assert is_valid(CORE, "types")
    assert is_valid(TYPES["vocabulary"], "types")
    assert "namespace" not in CORE


def test_core_types_use_only_what_the_core_has():
    names = {item["name"] for item in CORE["types"]}
    units = {item["name"]: item["units"] for item in CORE["quantities"]}
    for item in CORE["types"]:
        assert item.get("parent") is None or item["parent"] in names
        for rule in [item.get("index"), item.get("values"), item.get("otherColumns"), *item.get("columns", [])]:
            if rule and "quantity" in rule:
                assert rule.get("unit", units[rule["quantity"]][0]) in units[rule["quantity"]]


@pytest.mark.parametrize("case", TYPES["cases"], ids=lambda case: case["name"])
def test_type_case_is_well_formed(case):
    variable = {"name": "v", "entityType": "session", "file": {"pattern": "a"}, **case["variable"]}
    assert is_valid({"formatVersion": "1", "variables": [variable]}, "variables")
    assert ("expected" in case) != ("error" in case)
    assert case.get("error") in (None, "type-mismatch", "unit-mismatch", "unknown-data-type")
    for table in (case["table"], case.get("expected", case["table"])):
        columns = table["columns"] + ([table["index"]] if "index" in table else [])
        assert len({len(column["values"]) for column in columns}) == 1


@pytest.mark.parametrize("case", PATHS, ids=lambda case: case["name"])
def test_path_case_is_well_formed(case):
    variable = {"name": "v", "entityType": "session", "file": case["file"]}
    assert is_valid({"formatVersion": "1", "variables": [variable]}, "variables")
    assert ("expected" in case) != ("error" in case)
    assert case.get("error") in (None, "invalid-name")
    if "expected" in case:
        *folders, name = case["expected"].split("/")
        file = {"name": name, **({"subfolder": "/".join(folders)} if folders else {})}
        assert is_valid({"formatVersion": "1", "variables": [{**variable, "file": file}]}, "variables")


@pytest.mark.parametrize("cases", [DOCUMENTS, TYPES["cases"], PATHS], ids=["documents", "types", "paths"])
def test_case_names_are_unique(cases):
    names = [case["name"] for case in cases]
    assert len(set(names)) == len(names)
