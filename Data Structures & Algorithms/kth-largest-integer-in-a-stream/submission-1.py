import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = nums.copy()
        heapq.heapify_max(self.heap)
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush_max(self.heap, val)
        heap_copy = self.heap.copy()
        for i in range(self.k - 1):
            heapq.heappop_max(heap_copy)
        return heap_copy[0]


        
