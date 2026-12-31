from math import sqrt
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []

        for i in range(len(points)):
            distance = sqrt((points[i][0] - 0)**2 + (points[i][1] - 0)**2)
            if len(heap) < k:
                heapq.heappush_max(heap, (distance, points[i]))
                continue
            if distance < heap[0][0]:
                heapq.heappop_max(heap)
                heapq.heappush_max(heap, (distance, points[i]))
        
        output = []

        for i in range(len(heap)):
            output.append(heap[i][1])

        return output

            