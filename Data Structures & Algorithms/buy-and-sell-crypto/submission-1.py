class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b = 0
        e = 1
        max_so_far = 0
        if len(prices) == 1:
            return 0
        while e < len(prices):
            if prices[b] > prices[e] and e != len(prices) - 1:
                b = e
                e += 1
            max_so_far = max(max_so_far, prices[e] - prices[b])
            e += 1
        return max_so_far
        


            
        