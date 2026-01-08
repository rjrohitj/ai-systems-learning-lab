from src.schemas.video_metadata import VIDEO_METADATA_SCHEMA


def validate_item(item):
    """
    Validate the structural shape of a single input item.

    Returns:
        A list of error messages. Empty list means valid.
    """
    errors = []

    if not isinstance(item, dict):
        return ["Item is not a dictionary"]

    required_fields = VIDEO_METADATA_SCHEMA["required_fields"]

    for field, expected_type in required_fields.items():
        if field not in item:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(item[field], expected_type):
            errors.append(
                f"Field '{field}' must be of type {expected_type.__name__}"
            )

    return errors
