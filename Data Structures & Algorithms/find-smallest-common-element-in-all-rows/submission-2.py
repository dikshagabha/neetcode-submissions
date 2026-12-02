class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        # mat = sorted(mat)
        m = {}
        # def union_find(arr1, arr2):
        #     res = []
        #     for i in arr2:
        #         if i in arr1:
        #             res.append(i)

        #     return res

        # res = mat[0]
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                m[mat[i][j]] = m.get(mat[i][j], 0)+1
        res = float('inf')
        for r, c in m.items():
            if c==len(mat):
                res=min(res, r)
        if res==float('inf'):
            return -1
        return res