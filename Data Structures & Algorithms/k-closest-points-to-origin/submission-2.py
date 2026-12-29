import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        res = []
        for i, v in enumerate(points):
            distance = math.sqrt(v[0] ** 2 + v[1] ** 2)
            heapq.heappush(heap, (distance, i))
        for _ in range(k):
            res.append(points[heapq.heappop(heap)[1]])
        return res


        
