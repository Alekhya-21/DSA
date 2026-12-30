# # Definition for a binary tree node.
# # class TreeNode:
# #     def __init__(self, val=0, left=None, right=None):
# #         self.val = val
# #         self.left = left
# #         self.right = right
# class Solution:
#     def postorderTraversal(self, root: TreeNode | None) -> list[int]:
#         if root==None:
#             return []
#         stack1=[root]
#         stack2=[]
#         res=[]
#         while stack1:
#             node=stack1.pop()
#             stack2.append(node)
#             if node.left:
#                 stack1.append(node.left)
#             if node.right:
#                 stack1.append(node.right)
#         while stack2:
#             node=stack2.pop()
#             res.append(node.val)
#         return res

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        stack=[]
        res=[]
        while stack or root:
            if root:
                stack.append(root)
                root=root.left
            else:
                node=stack[-1]
                if node.right:
                    root=node.right
                    node.right=None
                else:
                    node=stack.pop()
                    res.append(node.val)
        return res