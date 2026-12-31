from typing import List
import heapq

class Solution:
    def getSkyline(self, buildings: List[List[int]]) -> List[List[int]]:
        events = []

        for left, right, height in buildings:
            events.append((left, -height))
            events.append((right, height))

        events.sort()

        heap = [0]
        active = {0: 1}
        result = []
        prev_height = 0

        for x, height in events:
            if height < 0:
                h = -height
                active[h] = active.get(h, 0) + 1
                heapq.heappush(heap, -h)
            else:
                active[height] -= 1

            while heap and active[-heap[0]] == 0:
                heapq.heappop(heap)

            current_height = -heap[0]

            if current_height != prev_height:
                result.append([x, current_height])
                prev_height = current_height

        return result