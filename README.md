# Crunch

Crunch is a lightweight command-line tool for inspecting CSV files. It is designed to make it easy to quickly look at tabular data from the terminal without opening a spreadsheet or writing extra scripts.

## What it does

The project is still early, but the goal is to provide a simple way to perform simple queries on data, hence the name `Crunch` - as you are `Crunch`ing data.

Once complete, Crunch will let you:

- Load a CSV (or, later, Excel) file
- Filter rows with `--where` conditions (`=`, `==`, `!=`, `>`, `<`, `>=`, `<=`)
- Aggregate a column (`sum`, `avg`, `min`, `max`, `count`, `median`)
- Optionally group results by another column before aggregating

## Why it exists

CSV files are common in data work, but they are not always easy to inspect quickly in a terminal. Crunch aims to be a small, focused tool for fast data checks and basic exploration - something between "open it in Excel" and "write a one-off pandas script."

## Planned usage

The tool will likely be used for quick queries like this:

```bash
crunch --in data.csv --sum Sales
```

or, with a filter:

```bash
crunch --in data.csv --where "Price>10" --sum Sales
```

or, grouped:

```bash
crunch --in data.csv --sum Sales --groupby Region
```

or:

```bash
python -m crunch --in data.csv --where "Price>10" --sum Sales --groupby Region
```

It will focus on being simple and readable, with a small set of features centered around CSV inspection rather than full data processing.

## Current status (progress)

The core logic is implemented and tested; the CLI layer connecting it all together is not yet built.

- **Loader** (`src/crunch/loader.py`) - reads CSV files into a pandas DataFrame. Raises clear errors for missing files or unsupported file types.
- **Query** (`src/crunch/query.py`) - parses `--where`-style condition strings (e.g. `"Sales>150"`) and filters a DataFrame accordingly. Supports `=`, `==`, `!=`, `>`, `<`, `>=`, `<=`.
- **Aggregate** (`src/crunch/aggregate.py`) - computes `sum`, `avg`, `min`, `max`, `count`, and `median` on a column, with optional `groupby` support (returns one result per group).
- **Exceptions** (`src/crunch/exceptions.py`) - custom, catchable error types (`ColumnNotFoundError`, `InvalidConditionError`, `InvalidOperatorError`, `InvalidOperationError`, etc.) so the eventual CLI can show clean error messages instead of raw tracebacks.
- Unit tests exist for all of the above in `tests/`, using a shared sample `DataFrame` fixture defined in `conftest.py`.
- README and project skeleton created.

## Next major addition — CLI usability (roadmap)

The next focus is wiring the existing logic (loader, query, aggregate) together behind an actual command-line interface. Planned items:

- Provide a `crunch` entry point script and support `python -m crunch`.
- Build `cli.py`: parse `--in`, `--where`, `--sum`/`--avg`/etc., and `--groupby` flags, and call the underlying modules in sequence.
- Catch the custom exceptions at the CLI boundary and print user-friendly error messages instead of raw tracebacks.
- Add a small help/usage guide (`--help`) and sensible defaults for terminal output (pretty-printing tables via `rich` or `tabulate`).
- Keep the CLI small and composable.

## Possible Additions

- `--export` flag to write results to a file (CSV/JSON) instead of printing.
- Support multiple simultaneous aggregations (e.g. `--sum Sales --avg Price`).
