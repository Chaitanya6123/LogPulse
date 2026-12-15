from datetime import datetime

from src.core.priority_manager import PriorityManager
from src.models.incident import Incident


def test_highest_severity_has_priority():
    queue = PriorityManager()

    queue.add(Incident("INC-001", datetime.now(), severity_score=3))
    queue.add(Incident("INC-002", datetime.now(), severity_score=9))
    queue.add(Incident("INC-003", datetime.now(), severity_score=5))

    assert queue.peek().incident_id == "INC-002"


def test_processing_order():
    queue = PriorityManager()

    queue.add(Incident("INC-001", datetime.now(), severity_score=3))
    queue.add(Incident("INC-002", datetime.now(), severity_score=9))
    queue.add(Incident("INC-003", datetime.now(), severity_score=5))

    order = [queue.pop().incident_id for _ in range(3)]

    assert order == ["INC-002", "INC-003", "INC-001"]


def test_empty_queue():
    queue = PriorityManager()

    assert queue.peek() is None
    assert queue.pop() is None
def test_duplicate_incident_is_not_added():
    queue = PriorityManager()
    incident = Incident(
        "INC-001",
        datetime.now(),
        severity_score=5,
    )

    queue.add(incident)
    queue.add(incident)

    assert len(queue) == 1
    assert queue.pop().incident_id == "INC-001"
    assert len(queue) == 0

def test_existing_incident_priority_can_be_refreshed():
    queue = PriorityManager()

    first = Incident("INC-001", datetime.now(), severity_score=3)
    second = Incident("INC-002", datetime.now(), severity_score=8)

    queue.add(first)
    queue.add(second)

    first.severity_score = 10
    queue.refresh()

    assert queue.peek().incident_id == "INC-001"