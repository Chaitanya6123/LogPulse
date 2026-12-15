from datetime import datetime, timedelta

from src.core.rolling_window import RollingWindow
from src.models.log_event import LogEvent


def test_add_recent_event():
    window = RollingWindow(5)
    event = LogEvent(
        "EVT-001", datetime.now(), "ERROR", "database", "Connection failed"
    )

    window.add(event)

    assert len(window) == 1
    assert window.get_events() == [event]


def test_expired_events_are_removed():
    window = RollingWindow(5)
    now = datetime.now()

    old_event = LogEvent(
        "EVT-001", now - timedelta(minutes=10), "ERROR", "database", "Old error"
    )
    recent_event = LogEvent(
        "EVT-002", now, "WARNING", "api", "Recent warning"
    )

    window.add(old_event)
    window.add(recent_event)

    assert len(window) == 1
    assert window.get_events() == [recent_event]