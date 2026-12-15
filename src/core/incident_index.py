
from src.models.incident import Incident


class IncidentIndex:
    """
    Custom Hash Map for storing and retrieving incidents.

    Collision resolution: Separate Chaining.
    """

    def __init__(self, capacity: int = 16):
        if capacity <= 0:
            raise ValueError("Capacity must be greater than zero.")

        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, incident_id: str) -> int:
        """Generate a bucket index for an incident ID."""
        return hash(incident_id) % self.capacity

    def insert(self, incident: Incident) -> None:
        """Insert a new incident or update an existing one."""
        index = self._hash(incident.incident_id)
        bucket = self.buckets[index]

        for position, (key, _) in enumerate(bucket):
            if key == incident.incident_id:
                bucket[position] = (incident.incident_id, incident)
                return

        bucket.append((incident.incident_id, incident))
        self.size += 1

    def get(self, incident_id: str) -> Incident | None:
        """Retrieve an incident by its ID."""
        index = self._hash(incident_id)

        for key, incident in self.buckets[index]:
            if key == incident_id:
                return incident

        return None

    def remove(self, incident_id: str) -> bool:
        """Remove an incident by its ID."""
        index = self._hash(incident_id)
        bucket = self.buckets[index]

        for position, (key, _) in enumerate(bucket):
            if key == incident_id:
                bucket.pop(position)
                self.size -= 1
                return True

        return False

    def contains(self, incident_id: str) -> bool:
        """Check whether an incident exists."""
        return self.get(incident_id) is not None

    def __len__(self) -> int:
        return self.size
