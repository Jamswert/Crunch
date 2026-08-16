# Crunch

Crunch is a lightweight command-line tool for inspecting CSV files. It is designed to make it easy to quickly look at tabular data from the terminal without opening a spreadsheet or writing extra scripts.

## What it does

The project is still early, but the goal is to provide a simple way to perform simple queries on data, hence the name `Crunch`
as you are `Crunch`ing data

## Why it exists

CSV files are common in data work, but they are not always easy to inspect quickly in a terminal. Crunch aims to be a small, focused tool for fast data checks and basic exploration.

## Planned usage

The tool will likely be used like this:

```bash
crunch --sum --where "Sales>100" --in data.csv
```

or:

```bash
python -m crunch --sum --where "Sales>100" --in data.csv
```

It will focus on being simple and readable, with a small set of features centered around CSV inspection rather than full data processing.

## Current status

This project is still in the early stages, so the README is intentionally brief. The aim is to keep the tool easy to understand and useful for quick CSV checks as it grows.
