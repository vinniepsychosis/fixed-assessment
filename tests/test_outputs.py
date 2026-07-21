import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_has_required_fields():
    report = _load_report()
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in report, f"report.json missing '{field}'"


def test_total_requests_correct():
    report = _load_report()
    assert report["total_requests"] == _expected()["total_requests"]


def test_unique_ips_correct():
    report = _load_report()
    assert report["unique_ips"] == _expected()["unique_ips"]


def test_top_path_correct():
    report = _load_report()
    assert report["top_path"] == _expected()["top_path"]
