import json


def load_items(path: str):
    """
    Load raw input items from a data source.

    This function is intentionally dumb.
    It does not validate, interpret, or modify data.
    """
    with open(path, "r") as f:
        return json.load(f)
