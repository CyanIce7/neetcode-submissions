class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        dp1 = [0] * len(nums)
        dp1[0], dp1[1] = nums[0], 0
        for i in range(2, len(nums) - 1):
            if i > 2:
                dp1[i] = max(dp1[i-2] + nums[i], dp1[i-3] + nums[i])
            else:
                dp1[i] = dp1[i-2] + nums[i]
        dp2 = [0] * len(nums)
        dp2[0], dp2[1] = 0, nums[1]
        for i in range(2, len(nums)):
            if i > 2:
                dp2[i] = max(dp2[i-2] + nums[i], dp2[i-3] + nums[i])
            else:
                dp2[i] = dp2[i-2] + nums[i]
        print(dp1, dp2)
        return max(dp1[-2], dp1[-3], dp2[-1], dp2[-2])