"""
题目: Invert Binary tree 
来源: Leetcode 226
算法: 
时间复杂度: 运用recursive time complexity analysis得到O(n)
空间复杂度: O(n) - 递归需要占用 call stack，递归最深能走多少层，栈里最多就同时压了多少个 stack frames

"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        def traversal(node):
            # if node is None:
            #     return
            node.left, node.right = node.right, node.left
            if node.left:
                traversal(node.left)
            if node.right:
                traversal(node.right)
        traversal(root)
        
        return root
            