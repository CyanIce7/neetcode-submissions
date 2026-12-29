import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            fst_max = stones[0]
            if len(stones) == 2:
                snd_max = stones[1]
            else:
                snd_max = max(stones[1], stones[2])
            heapq.heappop_max(stones)
            heapq.heappop_max(stones)
            if snd_max < fst_max:
                heapq.heappush_max(stones, fst_max - snd_max)
        if len(stones) == 0:
            return 0
        else:
            return stones[0]