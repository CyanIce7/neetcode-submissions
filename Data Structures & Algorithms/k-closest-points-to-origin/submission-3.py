import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []
        for i, v in enumerate(points):
            distance = math.sqrt(v[0] ** 2 + v[1] ** 2)
            heapq.heappush_max(heap, (distance, i))
            if len(heap) > k:
                heapq.heappop_max(heap)
        while len(heap) > 0:
            res.append(points[heapq.heappop_max(heap)[1]])
        return res


        
