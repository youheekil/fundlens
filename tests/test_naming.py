import pytest

from fundlens.naming import table_name


def test_builds_full_table_name():
    assert table_name("dev", "silver", "fact_position") == "fundlens_dev.silver.fact_position"


@pytest.mark.parametrize(
    ("env", "layer", "table"),
    [
        ("test", "silver", "fact_position"),
        ("dev", "platinum", "fact_position"),
        ("dev", "silver", "fact position"),
    ],
)
def test_rejects_invalid_names(env, layer, table):
    with pytest.raises(ValueError):
        table_name(env, layer, table)
