import json

def validate_report(filepath):
    with open(filepath, 'r') as f:
        data = json.load(f)
    return data
