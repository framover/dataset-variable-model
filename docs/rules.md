# Rules for readers

The schemas say what a document may hold. This page says what a reader does with it. The cases in
[conformance/types.json](../conformance/types.json) test the rules on tables, and those in
[conformance/paths.json](../conformance/paths.json) the path of a file; rules without a case yet are listed at the end.

## Finding the file

- `entityType` and `dataLocation` name an entity type and a data location of the DSM document.
- `file` is a file pattern of the DSM document, or a file name or wildcard in the entity's folder. A wildcard or pattern that
  matches more than one file is an error, never a guess.
- A file is never outside the entity's folder. The parts of `subfolder`, the `name` and the `match` each stand for one folder
  or file: none is empty, `.` or `..`, holds `/` or `\`, or starts with a drive such as `D:`. The schema refuses such text.
- Metadata can hold such text too, so a reader checks a `name` again after filling its tokens, before it reads or writes. A
  name that breaks the rule is an `invalid-name`. A `match` is compared only with the names of the files in the folder.
- `alternatives` are other places of the same variable, for entities that lack the first. An alternative shares the name, the
  entity type, the data type and, unless it states its own, the data location. It does not share the adapter, the path in the
  file, the unit or the columns. An entity with a file in two places is an error.

## Columns and units

- `columns` gives a column of the file its name in the variable. `from` is the column's name in the file, or its number from 0
  when it has none. A number does not find a column that has a name. Other columns keep their names.
- A column that is not in the file, or two columns that get the same name, is a `type-mismatch`.
- The unit of a column comes from the column's `unit`, from the variable's `unit` for number columns without one, or from the
  file. A file and a variable that state different units are a `unit-mismatch`.
- The variable's `unit` never applies to the column that orders the rows, such as time or an id.
- Values are never converted.

## Types

- A type is a kind of its `parent`, and all that the parent says holds for it too.
- Outside its vocabulary a type has the namespace in front: `neuro.Position`. Only the core has no namespace.
- `index` names what the rows are ordered by. A column of that name takes this role if the file gives no other order.
- A table must have every column that the type lists, unless it is `optional`, and may have more. `otherColumns` applies to
  those not listed.
- A `quantity` requires one of its units. A type with a `unit` gives that unit to a column that has none, and refuses another.
- A type without a `form` checks nothing itself.
- A data type that no vocabulary has is not checked. A `parent` that no vocabulary has is an `unknown-data-type`.

## Without a case yet

File patterns and wildcards, alternatives, arrays, the kinds `numbers`, `string` and `boolean`, and a type that is a kind of itself.
