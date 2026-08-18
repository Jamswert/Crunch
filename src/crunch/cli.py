import click
from tabulate import tabulate

from crunch.aggregate import compute_aggregate
from crunch.exceptions import (
    ColumnNotFoundError,
    InvalidOperationError,
    UnsupportedFileTypeError,
)
from crunch.loader import load_data
from crunch.query import apply_filter


@click.group()
def crunch():
    """A collection of command-line CSV Data Viewing Tools."""


@crunch.command()
@click.option(
    "-i",
    "--in",
    "path",
    type=click.Path(dir_okay=False, writable=True, resolve_path=True),
    default=None,
    help="Path to the file you want to query.",
)
@click.option(
    "-o",
    "--oper",
    "oper",
    type=str,
    default=None,
    help="Agreggate operations: [sum, avg, median, min, max, count] (OPTIONAL)",
)
@click.option(
    "-c",
    "--column",
    "column",
    type=str,
    default=None,
    help="Column to perform the operation to. (OPTIONAL but needed IF --oper is used.)",
)
@click.option(
    "-w",
    "--where",
    "where",
    type=str,
    default=None,
    help='Filter, e.g --where "Sales>150" (OPTIONAL)',
)
@click.option(
    "-g",
    "--groupby",
    "groupby",
    type=str,
    default=None,
    help="Column to group data set by. (OPTIONAL)",
)
def query(path, oper, column, where, groupby):
    """Queries a given CSV file for data."""
    df = None
    filtered_data = None
    aggregated_data = None

    try:
        df = load_data(path)
    except FileNotFoundError as e:
        print(e)
        return
    except UnsupportedFileTypeError as e:
        print(e)
        return

    if where:
        try:
            filtered_data = apply_filter(df, where)
        except ColumnNotFoundError as e:
            print(e)
            return
        except InvalidOperationError as e:
            print(e)
            return

    data_to_aggregate = filtered_data if where else df

    if oper:
        try:
            if column is None:
                raise ValueError(
                    "You need to enter a column to perform the operation to."
                )

            if groupby is None:
                aggregated_data = compute_aggregate(data_to_aggregate, column, oper)
            else:
                aggregated_data = compute_aggregate(
                    data_to_aggregate, column, oper, groupby
                )

        except ValueError as e:
            print(e)
            return
        except ColumnNotFoundError as e:
            print(e)
            return
        except InvalidOperationError as e:
            print(e)
            return

    if groupby:
        rows = list(aggregated_data.items())
        click.echo(
            tabulate(
                rows,
                headers=[groupby or "Group", f"{oper.title()} of {column}"],
                tablefmt="simple",
            )
        )
    else:
        click.echo(
            f"{oper} of {column} where {where if where else 'N/A'} = {aggregated_data}"
        )


if __name__ == "__main__":
    crunch(prog_name="crunch")
