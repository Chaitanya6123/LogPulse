from datetime import datetime

from src.core.incident_index import IncidentIndex
from src.models.incident import Incident


def test_insert_and_retrieve():
    index = IncidentIndex()
    incident = Incident("INC-001", datetime.now())

    index.insert(incident)

    assert index.get("INC-001") == incident
    assert len(index) == 1


def test_remove_incident():
    index = IncidentIndex()
    index.insert(Incident("INC-001", datetime.now()))

    assert index.remove("INC-001") is True
    assert index.get("INC-001") is None
    assert len(index) == 0


def test_duplicate_id_updates_incident():
    index = IncidentIndex()
    original = Incident("INC-001", datetime.now())
    updated = Incident("INC-001", datetime.now(), severity_score=8)

    index.insert(original)
    index.insert(updated)

    assert index.get("INC-001") == updated
    assert len(index) == 1