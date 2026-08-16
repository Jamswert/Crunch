import pytest

from crunch.aggregate import compute_aggregate
from crunch.exceptions import ColumnNotFoundError, InvalidOperationError


def test_compute_aggregate_sum(sample_df):
    result = compute_aggregate(sample_df, "Sales", "sum")
    assert result == 800


def test_compute_aggregate_avg(sample_df):
    result = compute_aggregate(sample_df, "Sales", "avg")
    assert result == 200.0


def test_compute_aggregate_min(sample_df):
    result = compute_aggregate(sample_df, "Sales", "min")
    assert result == 100


def test_compute_aggregate_max(sample_df):
    result = compute_aggregate(sample_df, "Sales", "max")
    assert result == 300


def test_compute_aggregate_count(sample_df):
    result = compute_aggregate(sample_df, "Sales", "count")
    assert result == 4


def test_compute_aggregate_median(sample_df):
    result = compute_aggregate(sample_df, "Sales", "median")
    assert result == 200.0


def test_compute_aggregate_grouped_sum(sample_df):
    result = compute_aggregate(sample_df, "Sales", "sum", groupby="Region")
    assert result == {"South": 100, "East": 250, "West": 450}


def test_compute_aggregate_grouped_avg(sample_df):
    result = compute_aggregate(sample_df, "Sales", "avg", groupby="Region")
    assert result == {"South": 100.0, "East": 250.0, "West": 225.0}


def test_compute_aggregate_grouped_count(sample_df):
    result = compute_aggregate(sample_df, "Sales", "count", groupby="Region")
    assert result == {"South": 1, "East": 1, "West": 2}


def test_compute_aggregate_groupby_column_same_as_aggregation_column(sample_df):
    result = compute_aggregate(sample_df, "Region", "count", groupby="Region")
    assert result == {"South": 1, "East": 1, "West": 2}


def test_compute_aggregate_sum_on_text_column(sample_df):
    result = compute_aggregate(sample_df, "Region", "sum")
    assert result == "SouthEastWestWest"


def test_compute_aggregate_min_on_text_column(sample_df):
    result = compute_aggregate(sample_df, "Region", "min")
    assert result == "East"


def test_compute_aggregate_max_on_text_column(sample_df):
    result = compute_aggregate(sample_df, "Region", "max")
    assert result == "West"


def test_compute_aggregate_count_no_missing_values(sample_df):
    result = compute_aggregate(sample_df, "Sales", "count")
    assert result == len(sample_df)


def test_compute_aggregate_column_doesnt_exist(sample_df):
    with pytest.raises(ColumnNotFoundError):
        compute_aggregate(sample_df, "CustomerID", "sum")


def test_compute_aggregate_operation_not_recognised(sample_df):
    with pytest.raises(InvalidOperationError):
        compute_aggregate(sample_df, "Sales", "total")


def test_compute_aggregate_groupby_doesnt_exist(sample_df):
    with pytest.raises(ColumnNotFoundError):
        compute_aggregate(sample_df, "Sales", "sum", groupby="CustomerID")


def test_compute_aggregate_avg_on_text_column(sample_df):
    with pytest.raises(TypeError):
        compute_aggregate(sample_df, "Region", "avg")


def test_compute_aggregate_median_on_text_column(sample_df):
    with pytest.raises(TypeError):
        compute_aggregate(sample_df, "Region", "median")
