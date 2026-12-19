class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = []
        heapq.heapify(l)

        for i in range(k):
            heapq.heappush(l, (-nums[i], i))
        
        res = [-l[0][0]]
        leftindex = 1
        for i in range(k, len(nums)):
            heapq.heappush(l, (-nums[i], i))
            while l[0][1]<leftindex:
                heapq.heappop(l)
            leftindex+=1
            res.append(-l[0][0])
            
        return res
            


            