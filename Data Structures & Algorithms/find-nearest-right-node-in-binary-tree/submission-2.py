class Solution:
    def findNearestRightNode(self, root: TreeNode, u: TreeNode) -> Optional[TreeNode]:

        q=[root]
        cur = []
        while q:
            #c = q.pop(0)
            cur = []
            for i in range(len(q)):
                curnode = q[i]
                if curnode==u:
                    if i<len(q)-1:
                        return q[i+1]
                    else:
                        return None
                if curnode.left:
                    cur.append(curnode.left)
                if curnode.right:
                    cur.append(curnode.right)

            q=cur
        return None