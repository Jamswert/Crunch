import operator
import re

import pandas as pd

from crunch.exceptions import (
    ColumnNotFoundError,
    InvalidConditionError,
    InvalidOperatorError,
)

CONDITION_PATTERN = re.compile(r"^(\w+)\s*(>=|<=|!=|==|=|>|<)\s*(.+)$")
OPERATORS = {
    "=": operator.eq,
    "==": operator.eq,
    "!=": operator.ne,
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
}


def parse_condition(condition: str):
    match = CONDITION_PATTERN.match(condition.strip())
    if not match:
        raise InvalidConditionError(f"Invalid condition: {condition!r}")
    column, oper, value = match.groups()
    return column, oper, value.strip()


def apply_filter(df: pd.DataFrame, condition: str) -> pd.DataFrame:
    column, oper, value = parse_condition(condition)
    if column not in df.columns:
        raise ColumnNotFoundError(f"Column {column} could not be found in the data.")

    oper_function = OPERATORS.get(oper, None)
    if oper_function is None:
        raise InvalidOperatorError(
            f"Operator: {oper} not defined in our dictionary, may be a typo, the following are allowed operators: {OPERATORS.keys()}"
        )
        return None

    try:
        value = float(value)
    except ValueError:
        pass

    search_field = oper_function(df[column], value)
    filtered_data = df[search_field]
    return filtered_data
