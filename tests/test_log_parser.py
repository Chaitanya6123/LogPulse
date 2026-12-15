from src.utils.log_parser import LogParser


def test_parse_valid_log_line():
    line = "2026-12-14 10:30:00 | ERROR | database | Connection timeout"

    event = LogParser.parse_line(line)

    assert event is not None
    assert event.severity == "ERROR"
    assert event.service == "database"
    assert event.message == "Connection timeout"


def test_parse_line_is_case_insensitive_for_severity():
    line = "2026-12-14 10:30:00 | error | database | Connection timeout"

    event = LogParser.parse_line(line)

    assert event is not None
    assert event.severity == "ERROR"


def test_invalid_log_line_returns_none():
    assert LogParser.parse_line("This is not a valid log") is None


def test_invalid_severity_returns_none():
    line = "2026-12-14 10:30:00 | UNKNOWN | database | Connection timeout"

    assert LogParser.parse_line(line) is None


def test_parse_file_assigns_event_ids():
    events = LogParser.parse_file("data/sample_logs/application.log")

    assert len(events) == 4
    assert events[0].event_id == "EVT-001"
    assert events[3].event_id == "EVT-004"

def test_parse_file_reports_invalid_lines(tmp_path):
    log_file = tmp_path / "test.log"

    log_file.write_text(
        "2026-12-14 10:30:00 | ERROR | database | Connection timeout\n"
        "INVALID LOG ENTRY\n"
        "2026-12-14 10:32:00 | WARNING | api | High latency\n",
        encoding="utf-8",
    )

    result = LogParser.parse_file_with_stats(str(log_file))

    assert result.total_lines == 3
    assert result.parsed_count == 2
    assert result.skipped_lines == 1
    assert result.invalid_line_numbers == [2]

def test_parse_empty_file_returns_empty_stats(tmp_path):
    log_file = tmp_path / "empty.log"
    log_file.write_text("", encoding="utf-8")

    result = LogParser.parse_file_with_stats(str(log_file))

    assert result.total_lines == 0
    assert result.parsed_count == 0
    assert result.skipped_lines == 0
    assert result.invalid_line_numbers == []
    assert result.events == []