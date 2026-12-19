class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        m = {}
        for i, j in nums1:
            m[i] = m.get(i, 0)+j
        for i, j in nums2:
            m[i] = m.get(i, 0)+j
        
        res = []
        for i in sorted(m):
            res.append([i, m[i]])
        
        return res