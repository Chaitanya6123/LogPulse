from src.core.inverted_index import InvertedIndex


def test_keyword_search():
    index = InvertedIndex()

    index.add("INC-001", "Database connection timeout")
    index.add("INC-002", "Database server unavailable")

    assert index.search("database") == {"INC-001", "INC-002"}
    assert index.search("timeout") == {"INC-001"}


def test_search_is_case_insensitive():
    index = InvertedIndex()
    index.add("INC-001", "Database Connection Failed")

    assert index.search("DATABASE") == {"INC-001"}


def test_remove_incident():
    index = InvertedIndex()

    index.add("INC-001", "Database connection timeout")
    index.add("INC-002", "Database server unavailable")
    index.remove("INC-001")

    assert index.search("database") == {"INC-002"}
    assert index.search("timeout") == set()