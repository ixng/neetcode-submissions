# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def max_depth(root):
            if not root:
                return 0 
            return 1 + max(max_depth(root.left),max_depth(root.right))
        
        queue = deque([root])
        if not root:
            return True
        while queue:
            curr = queue.popleft()

            if abs(max_depth(curr.left) - max_depth(curr.right)) > 1:
                return False
            
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)


        return True 