class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def find_min(root):
    if root is None:
        return None

    current = root
    while current.left is not None:
        current = current.left

    return current.value