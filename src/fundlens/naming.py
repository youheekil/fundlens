"""Builds full table names, so no code hard-codes dev or prod."""

ENVIRONMENTS = ("dev", "prod")
LAYERS = ("bronze", "silver", "gold")


def table_name(env: str, layer: str, table: str) -> str:
    """Return the full name, for example ``fundlens_dev.gold.lookthrough``."""
    if env not in ENVIRONMENTS:
        raise ValueError(f"Unknown environment {env!r}. Use one of {ENVIRONMENTS}.")
    if layer not in LAYERS:
        raise ValueError(f"Unknown layer {layer!r}. Use one of {LAYERS}.")
    if not table.isidentifier():
        raise ValueError(f"Invalid table name {table!r}.")
    return f"fundlens_{env}.{layer}.{table}"
