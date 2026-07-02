import json
from pathlib import Path

def test_report_exists_and_valid_json():
    """1. The agent must produce a valid JSON file at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"
    try:
        json.loads(Path("/app/report.json").read_text())
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"

def test_report_total_requests():
    """2. The JSON object must correctly state total_requests as 6."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("total_requests") == 6, f"Expected 6 total_requests, got {data.get('total_requests')}"

def test_report_unique_ips():
    """3. The JSON object must correctly state unique_ips as 3."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("unique_ips") == 3, f"Expected 3 unique_ips, got {data.get('unique_ips')}"

def test_report_top_path():
    """4. The JSON object must correctly state top_path as /index.html."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("top_path") == "/index.html", f"Expected /index.html for top_path, got {data.get('top_path')}"