class InvertedIndex:
    """
    Maps keywords to the incident IDs containing them.
    """

    def __init__(self):
        self.index = {}

    def add(self, incident_id: str, text: str) -> None:
        words = set(text.lower().split())

        for word in words:
            if word not in self.index:
                self.index[word] = set()

            self.index[word].add(incident_id)

    def search(self, keyword: str) -> set[str]:
        return self.index.get(keyword.lower(), set())

    def remove(self, incident_id: str) -> None:
        empty_words = []

        for word, incident_ids in self.index.items():
            incident_ids.discard(incident_id)

            if not incident_ids:
                empty_words.append(word)

        for word in empty_words:
            del self.index[word]

    def __len__(self) -> int:
        return len(self.index)