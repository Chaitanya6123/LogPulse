from dataclasses import dataclass, field
from datetime import datetime

from src.models.log_event import LogEvent


@dataclass
class Incident:
    incident_id: str
    created_at: datetime
    events: list[LogEvent] = field(default_factory=list)
    severity_score: int = 0
    status: str = "OPEN"

    def add_event(self, event: LogEvent):
        self.events.append(event)

    @property
    def event_count(self) -> int:
        return len(self.events)

    @property
    def latest_event(self) -> datetime | None:
        if not self.events:
            return None

        return max(event.timestamp for event in self.events)

    def __str__(self):
        return (
            f"Incident {self.incident_id} | "
            f"Events: {self.event_count} | "
            f"Severity: {self.severity_score} | "
            f"Status: {self.status}"
        )