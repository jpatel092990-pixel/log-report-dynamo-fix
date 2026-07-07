import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
REQUEST_RE = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[^"]+"')


def expected_summary():
    paths = Counter()
    ips = set()
    total = 0

    for raw_line in LOG_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()

        if not line:
            continue

        total += 1
        ips.add(line.split()[0])

        match = REQUEST_RE.search(line)
        assert match is not None, f"malformed request line in fixture: {line}"

        paths[match.group(1)] += 1

    max_count = max(paths.values())

    top_path = min(
        path
        for path, count in paths.items()
        if count == max_count
    )

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path,
    }


def load_report():
    return json.loads(
        REPORT_PATH.read_text(encoding="utf-8")
    )


def test_report_is_valid_json_with_exact_schema():
    """The report exists, is valid JSON, and contains exactly the three required keys."""
    assert REPORT_PATH.is_file(), "missing /app/report.json"

    report = load_report()

    assert isinstance(report, dict)
    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests_matches_log():
    """total_requests equals the number of non-empty access-log records."""
    report = load_report()

    assert type(report["total_requests"]) is int
    assert (
        report["total_requests"]
        == expected_summary()["total_requests"]
    )


def test_unique_ips_matches_log():
    """unique_ips equals the number of distinct client addresses in the log."""
    report = load_report()

    assert type(report["unique_ips"]) is int
    assert (
        report["unique_ips"]
        == expected_summary()["unique_ips"]
    )


def test_top_path_matches_request_frequency():
    """top_path is the most frequent request target with lexicographic tie-breaking."""
    report = load_report()

    assert isinstance(report["top_path"], str)
    assert (
        report["top_path"]
        == expected_summary()["top_path"]
    )
