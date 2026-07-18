from typing import Any


def validate_extraction(data: dict[str, Any], requested_fields: list[str]) -> list[str]:
    """
    Validate extracted data and return a list of validation notes.
    Checks for missing fields, null values, and confidence level.
    """
    notes = []
    confidence = data.get("confidence", "unknown")

    if confidence == "low":
        notes.append("OCR quality appears low — manual review recommended.")

    for field in requested_fields:
        if field not in data:
            notes.append(f"Field '{field}' was not found in the document.")
        elif data[field] is None:
            notes.append(f"Field '{field}' could not be extracted (null value).")

    null_fields = [k for k, v in data.items() if v is None and k != "confidence"]
    if null_fields and not requested_fields:
        notes.append(f"Some fields returned null: {', '.join(null_fields)}")

    return notes
