"""
题目: Binary Tree Inorder Traversal
来源: Leetcode 94
算法: general traversal node by node
时间复杂度: O(n)，每个节点只经历常数次操作 n 个节点 O(1) 操作
空间复杂度: O(n)
"""
from ast import List
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        return []
