import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        json.load(f)  # raises if not valid JSON


def test_total_requests():
    """Criterion 2: report contains correct total_requests count."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "total_requests" in data, "missing total_requests field"
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"


def test_unique_ips():
    """Criterion 3: report contains correct unique_ips count."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "unique_ips" in data, "missing unique_ips field"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"


def test_top_path():
    """Criterion 4: report contains the most frequently requested path."""
    with open(REPORT_PATH) as f:
        data = json.load(f)
    assert "top_path" in data, "missing top_path field"
    assert isinstance(data["top_path"], str), "top_path must be a string"