```
class TreeNode:
    def __init__(self, val, left=None, right=None):
       self.val = val
      self.left = left
      self.right = right
```
平衡二叉树只关心每个节点的左右子树高度差是否 ≤ 1。

实现方式
├── 递归 Recursion
│   └── 函数调用自己
│
└── 迭代 Iteration
    └── for / while 循环

搜索 / 遍历策略
├── DFS 深度优先搜索
└── BFS 广度优先搜索

DFS
├── 递归实现 系统帮你维护栈
└── 迭代实现（你自己写 stack 维护栈）

BFS
└── 通常迭代实现（queue）