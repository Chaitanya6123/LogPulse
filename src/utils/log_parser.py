
from dataclasses import dataclass
from datetime import datetime

from src.models.log_event import LogEvent


@dataclass
class ParseResult:
    events: list[LogEvent]
    total_lines: int
    skipped_lines: int
    invalid_line_numbers: list[int]

    @property
    def parsed_count(self) -> int:
        return len(self.events)


class LogParser:
    """
    Parses raw log lines into structured LogEvent objects.
    """

    TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"

    @staticmethod
    def parse_line(line: str) -> LogEvent | None:
        line = line.strip()

        if not line:
            return None

        parts = line.split(" | ", maxsplit=3)

        if len(parts) != 4:
            return None

        timestamp_text, severity, service, message = parts

        try:
            timestamp = datetime.strptime(
                timestamp_text,
                LogParser.TIMESTAMP_FORMAT,
            )
        except ValueError:
            return None

        severity = severity.upper().strip()

        if severity not in {
            "CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"
        }:
            return None

        if not service.strip() or not message.strip():
            return None

        return LogEvent(
            event_id="",
            timestamp=timestamp,
            severity=severity,
            service=service.strip(),
            message=message.strip(),
        )

    @staticmethod
    def parse_file_with_stats(file_path: str) -> ParseResult:
        events = []
        invalid_line_numbers = []
        total_lines = 0

        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                total_lines += 1
                event = LogParser.parse_line(line)

                if event is not None:
                    event.event_id = f"EVT-{line_number:03d}"
                    events.append(event)
                else:
                    invalid_line_numbers.append(line_number)

        return ParseResult(
            events=events,
            total_lines=total_lines,
            skipped_lines=len(invalid_line_numbers),
            invalid_line_numbers=invalid_line_numbers,
        )

    @staticmethod
    def parse_file(file_path: str) -> list[LogEvent]:
        return LogParser.parse_file_with_stats(file_path).events
