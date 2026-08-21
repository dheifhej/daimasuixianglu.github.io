```
# Inorder traversal 的 Null marker point 写法
"""
题目: Binary Tree Inorder Traversal
来源: Leetcode 94
算法: Null marker approach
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
        stack = []
        result = []

        if root is not None:
            stack.append(root)

        while stack:
            node = stack.pop()

            if node is not None:
                if node.right:
                    stack.append(node.right)
                stack.append(node)
                stack.append(None)
                if node.left:
                    stack.append(node.left)
                continue
            else:
                node = stack.pop()
                result.append(node.val)
        return result
```

```
"""
题目: Binary Tree Inorder Traversal
来源: Leetcode 94
算法: boolean marker approach (其实是null pointer的 显式)
时间复杂度: O(n)，每个节点最多被弹出两次，每次都是O(1)，所以总共O(n)
空间复杂度: O(n)，多了一个 Boolean，但只是常数级额外空间
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        stack = []

        if root is not None:
            stack.append((root, False))

        while stack:
            node, arranged = stack.pop()    # 也可以取名叫visited

            if arranged:   # 表示该节点和两个儿子位次之前已经安排过了，现在可以收割节点了
                result.append(node.val)
                continue
            else:
                if node.right:
                    stack.append((node.right, False))

                stack.append((node, True))

                if node.left:
                    stack.append((node.left, False))
        return result
```