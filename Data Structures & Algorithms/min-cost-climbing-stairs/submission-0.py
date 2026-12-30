class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = []
        for i in range(len(cost)):
            if i == 0 or i == 1:
                dp.append(0)
            else:
                dp.append(min(cost[i-1] + dp[i-1], cost[i-2]+dp[i-2]))
        dp.append(min(cost[-1] + dp[-1], cost[-2] + dp[-2]))
        return dp[-1]