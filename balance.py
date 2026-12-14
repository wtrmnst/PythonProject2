def height(root):
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))


def is_balanced(root):
    def check(node):
        if node is None:
            return 0
        lh = check(node.left)
        if lh == -1:
            return -1
        rh = check(node.right)
        if rh == -1:
            return -1
        if abs(lh - rh) > 1:
            return -1
        return 1 + max(lh, rh)

    return check(root) != -1
