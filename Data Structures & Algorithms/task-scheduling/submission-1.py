from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        freq = dict(Counter(tasks))
        cooling_period = {}
        cycle = 0

        heap = [(count, key) for key, count in freq.items()]
        heapq.heapify_max(heap)

        while heap or cooling_period:

            cycle += 1

            # Skip unnecessary idle cycles
            if not heap:
                cycle = max(cycle, min(cooling_period.values()))

            for key in list(cooling_period):
                if cooling_period[key] <= cycle:
                    heapq.heappush_max(heap, key)
                    del cooling_period[key]


            if heap:
                task = heapq.heappop_max(heap)
                task = (task[0] - 1, task[1])

                if task[0] != 0:
                    cooling_period[task] = cycle + n + 1

        return cycle