
class MinHeap:

    def __init__(self):
        # Create an empty heap
        self.heap = []

    def insert(self, value):
        # Add the new value at the end
        self.heap.append(value)

        # Find the index of the new value
        i = len(self.heap) - 1

        # Sift-Up
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[i] < self.heap[parent]:

                # Swap child and parent
                self.heap[i], self.heap[parent] = (
                    self.heap[parent], self.heap[i]
                )

                i = parent

            else:
                break

    def extract_min(self):
        # Check if heap is empty
        if len(self.heap) == 0:
            return None

        # Save the smallest value
        minimum = self.heap[0]

        # Remove the last element
        last = self.heap.pop()

        # If the heap is now empty
        if len(self.heap) == 0:
            return minimum

        # Move the last element to the root
        self.heap[0] = last

        # Sift-Down
        i = 0

        while True:
            left = 2 * i + 1
            right = 2 * i + 2

            smallest = i

            # Check left child
            if (left < len(self.heap) and
                    self.heap[left] < self.heap[smallest]):
                smallest = left

            # Check right child
            if (right < len(self.heap) and
                    self.heap[right] < self.heap[smallest]):
                smallest = right

            # Swap if a child is smaller
            if smallest != i:
                self.heap[i], self.heap[smallest] = (
                    self.heap[smallest], self.heap[i]
                )

                i = smallest

            else:
                break

        return minimum

    def peek(self):
        # Return the smallest value without removing it
        if self.is_empty():
            return None

        return self.heap[0]

    def is_empty(self):
        return len(self.heap) == 0


# -------------------------------
# Testing the MinHeap class
# -------------------------------

if __name__ == "__main__":

    heap = MinHeap()

    heap.insert(3)
    heap.insert(6)
    heap.insert(9)
    heap.insert(12)
    heap.insert(8)
    heap.insert(15)
    heap.insert(20)
    heap.insert(2)

    print("Heap:", heap.heap)

    print("Minimum value:", heap.peek())

    print("Extracted:", heap.extract_min())

    print("Remaining heap:", heap.heap)

    print("Is heap empty?", heap.is_empty())
