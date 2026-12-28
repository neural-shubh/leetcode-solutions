from typing import List
import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        visited = set()
        min_heap = [(0, 0)]
        total_cost = 0

        while len(visited) < n:
            cost, node = heapq.heappop(min_heap)

            if node in visited:
                continue

            visited.add(node)
            total_cost += cost

            x1, y1 = points[node]

            for nxt in range(n):
                if nxt not in visited:
                    x2, y2 = points[nxt]
                    distance = abs(x1 - x2) + abs(y1 - y2)

                    heapq.heappush(min_heap, (distance, nxt))

        return total_cost