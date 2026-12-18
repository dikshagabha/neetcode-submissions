class SparseVector:
    def __init__(self, nums: List[int]):
        self.num = nums
        self.dot = set()
        for i in range(len(nums)):
            if nums[i]!=0:
                self.dot.add(i)

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        res = 0
        indexes = self.dot & vec.dot
        print(indexes, self.dot, vec.dot)
        for i in indexes:
            res += (self.num[i]*vec.num[i])
        return res

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)
