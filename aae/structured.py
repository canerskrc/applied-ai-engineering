"""Validate a narrow JSON contract; never execute generated strings."""
import json


def parse_record(raw: str, schema: dict[str, type]) -> dict:
    def unique_object(pairs):
        result = {}
        for key, item in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = item
        return result

    def reject_constant(value):
        raise ValueError(f"Invalid JSON constant: {value}")

    value = json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)
    if type(value) is not dict or value.keys() != schema.keys():
        raise ValueError("Record shape mismatch")
    if any(type(value[key]) is not kind for key, kind in schema.items()):
        raise ValueError("Record type mismatch")
    return value
