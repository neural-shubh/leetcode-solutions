from collections import deque
from typing import List

class Solution:
    def minCost(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])

        dist = [[float('inf')] * cols for _ in range(rows)]
        dist[0][0] = 0

        queue = deque([(0, 0)])

        directions = [
            (0, 1),   # Right = 1
            (0, -1),  # Left = 2
            (1, 0),   # Down = 3
            (-1, 0)   # Up = 4
        ]

        while queue:

            r, c = queue.popleft()

            for i, (dr, dc) in enumerate(directions):

                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:

                    cost = 0 if grid[r][c] == i + 1 else 1

                    new_cost = dist[r][c] + cost

                    if new_cost < dist[nr][nc]:

                        dist[nr][nc] = new_cost

                        if cost == 0:
                            queue.appendleft((nr, nc))
                        else:
                            queue.append((nr, nc))

        return dist[rows - 1][cols - 1]