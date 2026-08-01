import json
import ijson

def validate_report(filepath):
    try:
        with open(filepath, 'rb') as f:
            for item in ijson.items(f, ''):
                return item
    except ijson.common.JSONError as e:
        raise json.JSONDecodeError(str(e), "", 0)

    # Handle empty file
    raise json.JSONDecodeError("Expecting value", "", 0)
