class PriorityQueue:
    def __init__(self):
        self._items = []

    def __len__(self):
        return len(self._items)

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item, priority):
        idx = len(self._items)
        for i in range(len(self._items)):
            if self._items[i][0] <= priority:
                idx = i
                break
        self._items.insert(idx, (priority, item))

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty priority queue")
        return self._items.pop()[1]

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty priority queue")
        return self._items[-1][1]
