class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def sum_tree(root):
    if root is None:
        return 0

    return root.value + sum_tree(root.left) + sum_tree(root.right)