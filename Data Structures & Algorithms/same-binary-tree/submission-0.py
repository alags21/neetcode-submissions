# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # we can do any traversal if we mark nonexistent children as null, this will give a unique representation of the tree
        # we can do iterative dfs, avoids recursion overhead
        # if the trees differ at any point, we can return false, if we get to the end of each tree without any differences, they are the same

        if not q and not p:
            return True
        if not q and p:
            return False
        if not p and q:
            return False

        stack = [(p,q)]

        while stack:
            n1, n2 = stack.pop()
            # if both are null:
            if not n1 and not n2:
                continue
            
            # if values are different:
            if not n1 or not n2 or n1.val != n2.val:
                return False

            stack.append((n1.left, n2.left))
            stack.append((n1.right, n2.right))
        return True