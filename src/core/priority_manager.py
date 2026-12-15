class PriorityManager:
    """
    Custom Binary Max-Heap Priority Queue.
    Higher severity scores receive higher priority.
    """

    def __init__(self):
        self.heap = []
        self.active_ids = set()

    def add(self, incident) -> None:
        incident_id = incident.incident_id

        if incident_id in self.active_ids:
            self.refresh()
            return

        self.heap.append(incident)
        self.active_ids.add(incident_id)
        self._heapify_up(len(self.heap) - 1)

    def _heapify_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[parent].severity_score >= self.heap[index].severity_score:
                break

            self.heap[parent], self.heap[index] = (
                self.heap[index],
                self.heap[parent],
            )

            index = parent

    def pop(self):
        if not self.heap:
            return None

        highest_priority = self.heap[0]
        self.active_ids.remove(highest_priority.incident_id)

        if len(self.heap) == 1:
            self.heap.pop()
            return highest_priority

        self.heap[0] = self.heap.pop()
        self._heapify_down(0)

        return highest_priority

    def _heapify_down(self, index: int) -> None:
        size = len(self.heap)

        while True:
            highest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left].severity_score > self.heap[highest].severity_score:
                highest = left

            if right < size and self.heap[right].severity_score > self.heap[highest].severity_score:
                highest = right

            if highest == index:
                break

            self.heap[index], self.heap[highest] = (
                self.heap[highest],
                self.heap[index],
            )

            index = highest

    def refresh(self) -> None:
        """Restore heap ordering after incident priorities change."""
        for index in range(len(self.heap) // 2 - 1, -1, -1):
            self._heapify_down(index)

    def peek(self):
        return self.heap[0] if self.heap else None

    def __len__(self) -> int:
        return len(self.heap)