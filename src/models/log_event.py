from dataclasses import dataclass
from datetime import datetime


@dataclass
class LogEvent:
    event_id: str
    timestamp: datetime
    severity: str
    service: str
    message: str

    def __str__(self):
        return (
            f"[{self.timestamp}] "
            f"{self.severity} | "
            f"{self.service} | "
            f"{self.message}"
        )