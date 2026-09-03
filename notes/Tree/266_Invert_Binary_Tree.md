树重要遍历思维：当 traversal 本身会修改树结构时，要特别注意“我接下来要走的指针有没有已经被我改掉”。比如这题中序遍历到一半会修改 left/right 指针，导致后半段遍历使用的是修改后的指针。
Preorder iterative traversal：
```
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        
        stack = [root]
        while stack:
            node = stack.pop()
            node.left, node.right = node.right, node.left
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return root
```

Inorder iterative traversal：
```
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        
        stack = []
        current_node = root
        while stack or current_node is not None:
            if current_node:
                stack.append(current_node)
                current_node = current_node.left
            else:
                node = stack.pop()
                # if node.right is not None:
                #     current_node = node.right
                current_node = node.right
                node.left, node.right = node.right, node.left
        return root
```