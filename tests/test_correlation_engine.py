from datetime import datetime, timedelta

from src.core.correlation_engine import CorrelationEngine
from src.models.log_event import LogEvent

from datetime import datetime, timedelta

from src.core.correlation_engine import CorrelationEngine
from src.models.log_event import LogEvent


def test_old_keyword_does_not_cause_false_correlation():
    engine = CorrelationEngine(window_minutes=5)

    start = datetime(2026, 12, 14, 10, 0, 0)

    old_event = LogEvent(
        "EVT-001",
        start,
        "ERROR",
        "database",
        "Connection timeout",
    )

    recent_event = LogEvent(
        "EVT-002",
        start + timedelta(minutes=4),
        "WARNING",
        "database",
        "Memory usage increasing",
    )

    new_event = LogEvent(
        "EVT-003",
        start + timedelta(minutes=5),
        "ERROR",
        "database",
        "Connection timeout",
    )

    engine.process_event(old_event)
    engine.process_event(recent_event)

    result = engine.process_event(new_event)

    # The old keyword is outside the recent event's context.
    assert result.incident_id != "INC-001"


def test_related_events_are_correlated():
    engine = CorrelationEngine()
    now = datetime.now()

    first = engine.process_event(
        LogEvent("EVT-001", now, "ERROR", "database", "Database connection timeout")
    )

    second = engine.process_event(
        LogEvent("EVT-002", now, "CRITICAL", "database", "Database connection failed")
    )

    assert first.incident_id == second.incident_id
    assert first.event_count == 2
    assert first.severity_score == 10


def test_different_services_create_separate_incidents():
    engine = CorrelationEngine()
    now = datetime.now()

    first = engine.process_event(
        LogEvent("EVT-001", now, "ERROR", "database", "Database connection timeout")
    )

    second = engine.process_event(
        LogEvent("EVT-002", now, "ERROR", "authentication", "Database connection timeout")
    )

    assert first.incident_id != second.incident_id
    assert len(engine.incidents) == 2


def test_expired_events_do_not_correlate():
    engine = CorrelationEngine(window_minutes=5)
    now = datetime.now()

    first = engine.process_event(
        LogEvent("EVT-001", now - timedelta(minutes=10), "ERROR", "database", "Database connection timeout")
    )

    second = engine.process_event(
        LogEvent("EVT-002", now, "ERROR", "database", "Database connection failed")
    )

    assert first.incident_id != second.incident_id


def test_priority_updates_after_severity_increases():
    engine = CorrelationEngine()
    now = datetime.now()

    first = engine.process_event(
        LogEvent("EVT-001", now, "WARNING", "database", "Database connection slow")
    )

    engine.process_event(
        LogEvent("EVT-002", now, "CRITICAL", "database", "Database connection failed")
    )

    assert engine.get_highest_priority_incident().incident_id == first.incident_id
    assert first.severity_score == 10

def test_custom_window_controls_correlation():
    start = datetime(2026, 12, 14, 10, 0, 0)

    first_event = LogEvent(
        "EVT-001",
        start,
        "ERROR",
        "database",
        "Connection timeout",
    )

    second_event = LogEvent(
        "EVT-002",
        start + timedelta(minutes=4),
        "ERROR",
        "database",
        "Connection timeout",
    )

    # A 3-minute window should create separate incidents.
    short_window = CorrelationEngine(window_minutes=3)
    first = short_window.process_event(first_event)
    second = short_window.process_event(second_event)

    assert first.incident_id != second.incident_id

    # A 5-minute window should correlate the same events.
    long_window = CorrelationEngine(window_minutes=5)
    first = long_window.process_event(first_event)
    second = long_window.process_event(second_event)

    assert first.incident_id == second.incident_id