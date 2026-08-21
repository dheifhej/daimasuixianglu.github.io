from typing import List, Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        list = []
        def dfs(node: Optional[TreeNode]):
            if node == None:
                return

            list.append(node.val)
            dfs(node.left)
            dfs(node.right)
        dfs(root)