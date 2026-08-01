import json
import pytest
from validate_report import validate_report

def test_validate_report_valid_json(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "report.json"
    data = {"key": "value"}
    p.write_text(json.dumps(data))

    result = validate_report(str(p))
    assert result == data

def test_validate_report_invalid_json(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    p = d / "invalid_report.json"
    p.write_text("{ invalid json }")

    with pytest.raises(json.JSONDecodeError):
        validate_report(str(p))

def test_validate_report_file_not_found():
    with pytest.raises(FileNotFoundError):
        validate_report("non_existent_file.json")

def test_validate_report_is_a_directory(tmp_path):
    d = tmp_path / "sub_dir"
    d.mkdir()

    with pytest.raises(IsADirectoryError):
        validate_report(str(d))
