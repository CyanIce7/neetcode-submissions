class Solution:
    def findMin(self, nums: List[int]) -> int:
        b = 0
        e = len(nums) - 1
        if nums[b] < nums[e] or len(nums) == 1:
            return nums[0]

        # Search for the cut
        while b < e:
            if b == e:
                return nums[b]
            m = (e + b) // 2
            if nums[b] < nums[m]:
                b = m
            elif nums[e] > nums[m]:
                e = m
            else:
                return min(nums[b], nums[e])
            
        
# [4,5,6,7,0,1,2]