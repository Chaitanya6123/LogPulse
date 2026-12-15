from collections import deque
from datetime import datetime, timedelta

from src.models.log_event import LogEvent


class RollingWindow:
    """
    Maintains log events within a configurable time window.
    """

    def __init__(self, window_minutes: int = 5):
        if window_minutes <= 0:
            raise ValueError("Window must be greater than zero.")

        self.window = timedelta(minutes=window_minutes)
        self.events = deque()

    def add(self, event: LogEvent) -> None:
        self.events.append(event)
        self._remove_expired(event.timestamp)

    def _remove_expired(self, current_time: datetime) -> None:
        cutoff = current_time - self.window

        while self.events and self.events[0].timestamp <= cutoff:
            self.events.popleft()

    def get_events(self) -> list[LogEvent]:
        return list(self.events)

    def __len__(self) -> int:
        return len(self.events)