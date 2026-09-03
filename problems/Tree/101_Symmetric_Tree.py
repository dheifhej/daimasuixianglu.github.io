"""
题目: Symmetric Tree
来源: Leetcode 101
算法: Recursive Traversal
时间复杂度: 
空间复杂度: 
"""
from typing import Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        def compare(node_1, node_2) -> bool:
            if not node_1 and not node_2:
                return True

            if not node_1 and node_2:
                return False

            if not node_2 and node_1:
                return False

            if node_1.val != node_2.val:
                return False

            inside = compare(node_1.right, node_2.left)
            outside = compare(node_1.left, node_2.right)
            return inside and outside
        return compare(root.left, root.right)

solution = Solution()
root = TreeNode(
    1,
    TreeNode(2, TreeNode(3), TreeNode(4)),
    TreeNode(2, TreeNode(4), TreeNode(3))
)

print(solution.isSymmetric(root))

            
        
