import pytest

from crunch.exceptions import ColumnNotFoundError, InvalidConditionError
from crunch.query import apply_filter, parse_condition


def test_parse_condition_single_equal_to():
    assert parse_condition("Sales=150") == ("Sales", "=", "150")


def test_parse_condition_double_equal_to():
    assert parse_condition("Sales==150") == ("Sales", "==", "150")


def test_parse_condition_greater_than():
    assert parse_condition("Sales>150") == ("Sales", ">", "150")


def test_parse_condition_less_than():
    assert parse_condition("Sales<150") == ("Sales", "<", "150")


def test_parse_condition_greater_than_or_equals():
    assert parse_condition("Sales>=150") == ("Sales", ">=", "150")


def test_parse_condition_less_than_or_equals():
    assert parse_condition("Sales<=150") == ("Sales", "<=", "150")


def test_parse_condition_not_equal_to():
    assert parse_condition("Sales!=150") == ("Sales", "!=", "150")


def test_parse_condition_with_spaces():
    assert parse_condition("Sales = 150") == ("Sales", "=", "150")


def test_parse_condition_with_no_spaces():
    assert parse_condition("Sales=150") == ("Sales", "=", "150")


def test_parse_malformed_condition():
    with pytest.raises(InvalidConditionError):
        parse_condition("Sales150")


def test_parse_condition_empty():
    with pytest.raises(InvalidConditionError):
        parse_condition("")


def test_parse_condition_unsupported():
    with pytest.raises(InvalidConditionError):
        parse_condition("Sales~150")


def test_apply_filter_equals(sample_df):
    result = apply_filter(sample_df, "Region=West")
    assert len(result) == 2
    assert all(result["Region"] == "West")


def test_apply_filter_greater_than(sample_df):
    result = apply_filter(sample_df, "Sales>150")
    assert len(result) == 2
    assert all(result["Sales"] > 150)


def test_apply_filter_less_than(sample_df):
    result = apply_filter(sample_df, "Sales<150")
    assert len(result) == 1
    assert all(result["Sales"] < 150)


def test_apply_filter_greater_equal_boundary(sample_df):
    result = apply_filter(sample_df, "Sales>=150")
    assert len(result) == 3
    assert all(result["Sales"] >= 150)


def test_apply_filter_less_equal_boundary(sample_df):
    result = apply_filter(sample_df, "Sales<=150")
    assert len(result) == 2
    assert all(result["Sales"] <= 150)


def test_apply_filter_not_equal(sample_df):
    result = apply_filter(sample_df, "Region!=West")
    assert len(result) == 2
    assert all(result["Region"] != "West")


def test_apply_filter_no_matches(sample_df):
    result = apply_filter(sample_df, "Sales>9999")
    assert result.empty


def test_apply_filter_all_match(sample_df):
    result = apply_filter(sample_df, "Sales>0")
    assert len(result) == len(sample_df)


def test_apply_filter_column_not_found(sample_df):
    with pytest.raises(ColumnNotFoundError):
        apply_filter(sample_df, "NotAColumn=West")


def test_apply_filter_numeric_value_against_text_column(sample_df):
    with pytest.raises(TypeError):
        apply_filter(sample_df, "Region>100")


def test_apply_filter_text_value_against_numeric_column(sample_df):
    result = apply_filter(sample_df, "Sales=abc")
    assert result.empty
