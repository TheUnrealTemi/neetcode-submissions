# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        io_map = {}
        for i in range(len(inorder)):
            io_map[inorder[i]] = i
        
        def splitTree(preorder, io_map, rootIndex, left, right):
            if left > right:
                return None
            
            root = TreeNode(preorder[rootIndex])
            mid = io_map[preorder[rootIndex]]

            if mid > left:
                root.left = splitTree(preorder, io_map, rootIndex+1, left, mid-1)
            if mid < right:
                root.right = splitTree(preorder, io_map, rootIndex+mid-left+1, mid+1, right)
            
            return root

        return splitTree(preorder, io_map, 0, 0, len(inorder)-1)
        

        
        