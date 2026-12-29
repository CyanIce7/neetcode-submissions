import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maxHeap = []
        for i in range(k):
            heapq.heappush_max(maxHeap, (nums[i], i))
        res = []
        l = 0
        r = k - 1
        while r < len(nums):

            while maxHeap[0][1] < l: # Out of range
                heapq.heappop_max(maxHeap)
            res.append(maxHeap[0][0]) # Maximum element in range
            l += 1
            r += 1
            if r < len(nums):
                heapq.heappush_max(maxHeap, (nums[r], r))
        return res
