# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # iterative 
        if not root:
            root = TreeNode(val)
            return root
        cur = root
        while True:
            if cur.val < val and cur.right:
                cur = cur.right
            elif cur.val > val and cur.left:
                cur = cur.left
            elif cur.val < val:
                cur.right = TreeNode(val)
                return root
            else:   # cur.val > val
                cur.left = TreeNode(val)
                return root
