"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        if node==None:
            return None
        created = {}
        def curnode(n):
            if n==None or n.val in created.keys():
                return
            if n.val not in created.keys():
                created[n.val] = Node(n.val) 
            for curneigh in n.neighbors:
                curnode(curneigh)
                created[n.val].neighbors.append(created[curneigh.val])

        curnode(node)
        return created[node.val]
        
