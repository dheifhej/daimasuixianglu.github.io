"""
题目: Binary tree level order traversal
来源: Leetcode 102
算法: recursive traversal
时间复杂度: O(n)
空间复杂度: 如果不计算返回结果 result（auxiliary space），递归调用栈取决于树高 h；
O(n) worst case due to the recursion stack (or O(h) auxiliary space)
"""
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def levelorder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []
        if root is None:
            return result
        def dfs(node, depth):
            if node is None:
                return
            if len(result) == depth: # 到一层右节点时2不等于1所以False
                result.append([])
            result[depth].append(node.val)

            if node.left:
                dfs(node.left, depth+1)
            if node.right:
                dfs(node.right, depth+1)

        dfs(root, 0)

        return result
            
