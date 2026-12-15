from src.core.incident_index import IncidentIndex
from src.core.inverted_index import InvertedIndex
from src.core.priority_manager import PriorityManager
from src.core.rolling_window import RollingWindow
from src.models.incident import Incident
from src.models.log_event import LogEvent


class CorrelationEngine:
    """
    Connects LogPulse data structures to correlate incoming log events.
    """

    SEVERITY_VALUES = {
        "CRITICAL": 10,
        "ERROR": 7,
        "WARNING": 4,
        "INFO": 1,
        "DEBUG": 0,
    }

    def __init__(self, window_minutes: int = 5):
        self.incidents = IncidentIndex()
        self.inverted_index = InvertedIndex()
        self.rolling_window = RollingWindow(window_minutes)
        self.priority_manager = PriorityManager()
        self.next_incident_id = 1

    def _get_severity_score(self, severity: str) -> int:
        return self.SEVERITY_VALUES.get(severity.upper(), 0)

    def _find_related_incident(self, event: LogEvent):
        stop_words = {
            "the", "and", "for", "from", "with",
            "this", "that", "was", "are", "has",
            "have", "into", "when", "then",
        }

        def extract_words(message):
            words = {
                word.strip(".,!?;:()[]{}")
                for word in message.lower().split()
            }

            return words - stop_words - {""}

        incoming_words = extract_words(event.message)

        if not incoming_words:
            return None

        candidates = {}

        # Use the inverted index to find possible incidents.
        for word in incoming_words:
            for incident_id in self.inverted_index.search(word):
                incident = self.incidents.get(incident_id)

                if incident is None:
                    continue

                recent_events = [
                    existing_event
                    for existing_event in incident.events
                    if event.timestamp - existing_event.timestamp
                    < self.rolling_window.window
                    and event.timestamp >= existing_event.timestamp
                    and existing_event.service.lower() == event.service.lower()
                ]

                # Only compare against keywords in recent events.
                matching_words = set()

                for existing_event in recent_events:
                    matching_words.update(
                        extract_words(existing_event.message)
                    )

                overlap = incoming_words.intersection(matching_words)

                if overlap:
                    candidates[incident_id] = len(overlap)

        if not candidates:
            return None

        return max(candidates, key=candidates.get)


    def process_event(self, event: LogEvent) -> Incident:
        self.rolling_window.add(event)

        related_id = self._find_related_incident(event)
        severity = self._get_severity_score(event.severity)

        if related_id:
            incident = self.incidents.get(related_id)
            incident.add_event(event)
            incident.severity_score = max(
                incident.severity_score, severity
            )

            self.inverted_index.add(
                incident.incident_id,
                f"{event.service} {event.message}",
            )

            self.priority_manager.refresh()

        else:
            incident_id = f"INC-{self.next_incident_id:03d}"
            self.next_incident_id += 1

            incident = Incident(
                incident_id=incident_id,
                created_at=event.timestamp,
                severity_score=severity,
            )

            incident.add_event(event)
            self.incidents.insert(incident)

            self.inverted_index.add(
                incident_id,
                f"{event.service} {event.message}",
            )

            self.priority_manager.add(incident)

        return incident

    def get_incident(self, incident_id: str):
        return self.incidents.get(incident_id)

    def get_highest_priority_incident(self):
        return self.priority_manager.peek()

    def get_recent_events(self):
        return self.rolling_window.get_events()