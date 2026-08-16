import pandas as pd
import pytest


@pytest.fixture
def sample_df():
    """A small deterministic data set to be used across numerous test files."""
    return pd.DataFrame(
        {
            "Region": ["South", "East", "West", "West"],
            "Sales": [100, 250, 150, 300],
            "Price": [10, 20, 15, 30],
        }
    )
