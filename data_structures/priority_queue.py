"""A priority queue built on the project's custom MinHeap."""

try:
    from .min_heap import MinHeap
except ImportError:  # Also allow running this file directly.
    from min_heap import MinHeap


class PriorityQueue:
    """Store (priority, item) pairs and remove them in priority order."""

    def __init__(self):
        self._heap = MinHeap()

    def push(self, priority, item):
        """Add an item with its priority."""
        self._heap.insert((priority, item))

    def pop_min(self):
        """Remove and return the smallest (priority, item) pair.

        Returns None when the queue is empty, matching MinHeap.extract_min().
        """
        return self._heap.extract_min()

    def is_empty(self):
        """Return True when the queue has no entries."""
        return self._heap.is_empty()


if __name__ == "__main__":
    queue = PriorityQueue()
    queue.push(5, "goal")
    queue.push(2, "start")
    queue.push(3, "middle")

    while not queue.is_empty():
        print(queue.pop_min())
