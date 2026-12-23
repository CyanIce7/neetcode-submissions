class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def findHours(k: int) -> int:
            total = 0
            for pile in piles:
                total += math.ceil(pile / k)
            return total

        # These are the eating rates
        b = 1
        e = max(piles)
        
        while b < e:
            m = (b + e) // 2
            time = findHours(m)
            if time > h:
                b = m + 1
            elif time <= h:
                e = m
        
        return e
