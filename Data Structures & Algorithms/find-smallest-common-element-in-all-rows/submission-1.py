class Solution:
    def smallestCommonElement(self, mat: List[List[int]]) -> int:
        mat = sorted(mat)

        def union_find(arr1, arr2):
            res = []
            for i in arr2:
                if i in arr1:
                    res.append(i)

            return res

        res = mat[0]
        for cur in mat[1:]:
            if cur[0]>res[-1]:
                return -1
            res= union_find(res, cur)

        
        return res[0]