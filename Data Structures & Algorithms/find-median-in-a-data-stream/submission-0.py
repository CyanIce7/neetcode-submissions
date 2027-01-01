import heapq

class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        self.total = 0
        self.median = 0
        
    def addNum(self, num: int) -> None:
        if self.min_heap == [] and self.max_heap == []:
            heapq.heappush_max(self.max_heap, num)
        elif num <= self.median:
            heapq.heappush_max(self.max_heap, num)
        else:
            heapq.heappush(self.min_heap, num)

        if len(self.min_heap) > len(self.max_heap):
            temp = heapq.heappop(self.min_heap)
            heapq.heappush_max(self.max_heap, temp)
        
        if len(self.max_heap) - 1 > len(self.min_heap):
            temp = heapq.heappop_max(self.max_heap)
            heapq.heappush(self.min_heap, temp)

        if len(self.min_heap) == len(self.max_heap):
            self.median = (self.max_heap[0] + self.min_heap[0]) / 2
        else:
            self.median = self.max_heap[0]

    def findMedian(self) -> float:
        return self.median
        