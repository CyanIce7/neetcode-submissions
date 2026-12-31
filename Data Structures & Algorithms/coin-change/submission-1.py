class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        dp = [-1] * (amount + 1)
        for i in coins:
            if i <= amount:
                dp[i] = 1

        for i in range(amount + 1):
            temp = []
            for j in coins:
                if i - j >= 0 and dp[i - j] != -1:
                    temp.append(dp[i - j])
            if temp != []:
                if dp[i] != -1:
                    dp[i] = min(min(temp) + 1, dp[i])
                else:
                    dp[i] = min(temp) + 1
        
        return dp[-1]