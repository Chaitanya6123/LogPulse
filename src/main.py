
import argparse

from src.core.correlation_engine import CorrelationEngine
from src.utils.log_parser import LogParser


def main():
    parser = argparse.ArgumentParser(
        description="LogPulse - Log Analysis and Incident Correlation"
    )

    parser.add_argument(
        "file",
        help="Path to the log file to analyze",
    )

    parser.add_argument(
        "--window-minutes",
        type=int,
        default=5,
        help="Time window for correlating events (default: 5 minutes)",
    )

    args = parser.parse_args()

    if args.window_minutes <= 0:
        parser.error("--window-minutes must be greater than zero.")

    try:
        parse_result = LogParser.parse_file_with_stats(args.file)
        events = parse_result.events
    except FileNotFoundError:
        print(f"Error: File not found: {args.file}")
        return

    engine = CorrelationEngine(
        window_minutes=args.window_minutes
    )

    for event in events:
        engine.process_event(event)

    print("\nLOGPULSE INCIDENT REPORT")
    print(f"Total log lines: {parse_result.total_lines}")
    print(f"Events successfully parsed: {parse_result.parsed_count}")
    print(f"Invalid lines skipped: {parse_result.skipped_lines}")
    print(f"Incidents detected: {len(engine.incidents)}")

    if parse_result.invalid_line_numbers:
        print(
            "Invalid line numbers: "
            + ", ".join(map(str, parse_result.invalid_line_numbers))
        )

    print("\nINCIDENT DETAILS")

    all_incidents = []

    for bucket in engine.incidents.buckets:
        for _, incident in bucket:
            all_incidents.append(incident)

    all_incidents.sort(
        key=lambda incident: incident.severity_score,
        reverse=True,
    )

    for incident in all_incidents:
        print(f"\n{incident}")
        print(f"Created: {incident.created_at}")
        print(f"Latest event: {incident.latest_event}")

        print("Associated events:")

        for event in incident.events:
            print(
                f"  [{event.timestamp}] "
                f"{event.severity} | "
                f"{event.service} | "
                f"{event.message}"
            )

    highest = engine.get_highest_priority_incident()

    if highest:
        print("\nHIGHEST PRIORITY INCIDENT")
        print(highest.incident_id)
        print(f"Severity score: {highest.severity_score}/10")


if __name__ == "__main__":
    main()
