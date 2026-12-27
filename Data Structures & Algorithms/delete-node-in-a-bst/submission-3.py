# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        # recursive with recursive minValueNode helper function
        if not root:
            return None

        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else:
            # root.val == key
            # cases of 0 or 1 child node
            if not root.left:
                return root.right
            elif not root.right: 
                return root.left 
            else:
                # cases 2 child node 
                # find the min value node from right subtree
                minNode = self.minValueNode(root.right)
                root.val = minNode.val
                root.right = self.deleteNode(root.right, minNode.val)
        
        return root 

    def minValueNode(self, root: Optional[TreeNode])-> Optional[TreeNode]:
        if root and not root.left:
            return root
        return self.minValueNode(root.left)

        