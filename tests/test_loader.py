import pytest

from crunch.exceptions import UnsupportedFileTypeError
from crunch.loader import load_data


def test_load_csv(tmp_path, sample_df):
    filepath = tmp_path / "test.csv"
    sample_df.to_csv(filepath, index=False)

    result = load_data(str(filepath))

    assert list(result.columns) == ["Region", "Sales", "Price"]
    assert len(result) == 4


def test_load_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("does_not_exist.csv")


def test_load_unsupported_extension(tmp_path):
    filepath = tmp_path / "test.txt"
    filepath.write_text("This is not a CSV file.")

    with pytest.raises(UnsupportedFileTypeError):
        load_data(str(filepath))
