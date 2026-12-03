
class Solution:
    def isSameTree(self, p, q):
        # If both nodes are empty, they are same
        if not p and not q:
            return True

        # If one node is empty, they are different
        if not p or not q:
            return False

        # If values are different, trees are not same
        if p.val != q.val:
            return False

        # Check left subtree and right subtree
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))
