class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


def build_balanced_bst(sorted_values):
    def build(left, right):
        if left > right:
            return None
        mid = (left + right) // 2
        return Node(sorted_values[mid], build(left, mid - 1), build(mid + 1, right))

    return build(0, len(sorted_values) - 1)
