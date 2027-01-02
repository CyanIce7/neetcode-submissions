"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        hash_map = {}

        def dfs(curr):
            if curr in hash_map:
                return hash_map[curr]
            else:
                copy = Node(curr.val)
                hash_map[curr] = copy

                for neighbor in curr.neighbors:
                    copy.neighbors.append(dfs(neighbor))

            return copy

        return dfs(node)

