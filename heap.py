class MinHeap:
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def push(self, value):
        self._data.append(value)
        idx = len(self._data) - 1
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] < self._data[parent]:
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty heap")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            idx = 0
            n = len(self._data)
            while True:
                left = 2 * idx + 1
                right = 2 * idx + 2
                smallest = idx
                if left < n and self._data[left] < self._data[smallest]:
                    smallest = left
                if right < n and self._data[right] < self._data[smallest]:
                    smallest = right
                if smallest != idx:
                    self._data[idx], self._data[smallest] = self._data[smallest], self._data[idx]
                    idx = smallest
                else:
                    break
        return top
