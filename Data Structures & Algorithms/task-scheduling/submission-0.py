import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cycles = 0
        hash_map = {}
        min_heap = []
        for task in tasks:
            if task not in hash_map:
                hash_map[task] = 1
            else:
                hash_map[task] += 1
            heapq.heappush(min_heap, (hash_map[task] - 1) * (n + 1))
        
        while min_heap:
            if cycles >= min_heap[0]:
                heapq.heappop(min_heap)
            cycles += 1

        return cycles