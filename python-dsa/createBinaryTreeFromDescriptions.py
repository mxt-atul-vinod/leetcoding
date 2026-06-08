# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from typing import List, Optional
from utils import TreeNode

class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
        parentMap = {} #child ka parent
        nodes = {}
        for parent, ofChild, isLeft in descriptions:
            if parent not in nodes:
                nodes[parent] = TreeNode(parent)
            if ofChild not in nodes:
                nodes[ofChild] = TreeNode(ofChild)
            parentNode = nodes[parent]
            childNode = nodes[ofChild]

            if isLeft == 1:
                parentNode.left = childNode
            else:
                parentNode.right = childNode

            if parent not in parentMap:
                parentMap[parent] = None
            parentMap[ofChild] = parent

        for ofChild, parent in parentMap.items():
            if parent is None:
                return nodes[ofChild]
        return None


descriptions = [[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]]
solution = Solution().createBinaryTree(descriptions)
print(solution);