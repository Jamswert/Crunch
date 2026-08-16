import pandas as pd

from crunch.exceptions import ColumnNotFoundError, InvalidOperationError

# CLI Facing names and respective pandas functions for NON-GROUPBY data.
AGGREGATORS = {
    "sum": pd.Series.sum,
    "avg": pd.Series.mean,
    "min": pd.Series.min,
    "max": pd.Series.max,
    "count": pd.Series.count,
    "median": pd.Series.median,
}

# CLI Facing names and their respective pandas functions for GROUBY data.
PANDAS_AGG_NAMES = {
    "sum": "sum",
    "avg": "mean",
    "min": "min",
    "max": "max",
    "count": "count",
    "median": "median",
}


def compute_aggregate(df: pd.DataFrame, column: str, operation: str, groupby=None):
    if column not in df.columns:
        raise ColumnNotFoundError(f"Column: {column} not found in the data.")

    if operation not in AGGREGATORS:
        raise InvalidOperationError(
            f"Operation: {operation!r} is not supported. "
            f"Allowed operations: {list(AGGREGATORS.keys())}"
        )

    if groupby is not None:
        if groupby not in df.columns:
            raise ColumnNotFoundError(
                f"Groupby column: {groupby} not found in the data."
            )
        return compute_grouped(df, column, operation, groupby)

    return compute_single(df, column, operation)


def compute_single(df: pd.DataFrame, column: str, operation: str):
    agg_function = AGGREGATORS[operation]
    return agg_function(df[column])


def compute_grouped(df: pd.DataFrame, column: str, operation: str, groupby: str):
    pandas_op_name = PANDAS_AGG_NAMES[operation]
    grouped_series = df.groupby(groupby)[column].agg(pandas_op_name)
    return grouped_series.to_dict()
