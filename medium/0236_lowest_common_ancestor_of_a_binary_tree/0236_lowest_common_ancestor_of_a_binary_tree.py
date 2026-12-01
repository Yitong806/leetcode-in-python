# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return self.postfix(root, p, q)

    def common_path(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        p_visit, q_visit, current_order = [], [], []
        self.prefix_dfs(root, p, q, current_order, p_visit, q_visit)
        ans = None
        for i in range(min(len(p_visit), len(q_visit))):
            if p_visit[i] is q_visit[i]:
                ans = p_visit[i]
            else:
                break
        return ans

    def prefix_dfs(self, root: TreeNode, p: TreeNode, q: TreeNode, current_order: list[TreeNode], p_visit: list[TreeNode], q_visit: list[TreeNode]):
        if root is None:
            return
        current_order.append(root)
        if root is p:
            p_visit.clear()
            for n in current_order:
                p_visit.append(n)
        if root is q:
            q_visit.clear()
            for n in current_order:
                q_visit.append(n)

        self.prefix_dfs(root.left, p, q, current_order, p_visit, q_visit)
        self.prefix_dfs(root.right, p, q, current_order, p_visit, q_visit)
        current_order.pop()

    def postfix(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        return self.postfix_dfs(root, p, q)

    def postfix_dfs(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root is None:
            return None
        left = self.postfix_dfs(root.left, p, q)
        right = self.postfix_dfs(root.right, p, q)

        if left and right:
            return root
        if root is p or root is q:
            return root
        return left or right