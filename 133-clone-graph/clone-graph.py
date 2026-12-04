"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        visited = {}

        def cloneNodeDfs(node: Optional['Node']) -> Optional['Node']:
            if not node:
                return None

            if node in visited:
                return visited[node]

            newNode = Node(node.val)
            visited[node] = newNode

            for neighbor in node.neighbors:
                newNode.neighbors.append(cloneNodeDfs(neighbor))

            return newNode
    
        return cloneNodeDfs(node)

        #Time complexity - O(V + E)
        #Space - O(V + E)