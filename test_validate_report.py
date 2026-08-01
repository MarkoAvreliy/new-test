import json
import pytest
from validate_report import validate_report

@pytest.fixture
def sub_dir(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    return d

def test_validate_report_valid_json(sub_dir):
    p = sub_dir / "report.json"
    data = {"key": "value"}
    p.write_text(json.dumps(data))

    result = validate_report(str(p))
    assert result == data

def test_validate_report_invalid_json(sub_dir):
    p = sub_dir / "invalid_report.json"
    p.write_text("{ invalid json }")

    with pytest.raises(json.JSONDecodeError):
        validate_report(str(p))

def test_validate_report_file_not_found():
    with pytest.raises(FileNotFoundError):
        validate_report("non_existent_file.json")
