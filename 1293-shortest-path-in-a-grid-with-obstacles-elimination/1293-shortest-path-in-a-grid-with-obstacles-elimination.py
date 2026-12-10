
from typing import List
from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:

        m, n = len(grid), len(grid[0])

        if k >= m + n - 2:
            return m + n - 2

        queue = deque([(0, 0, k, 0)])

        visited = [[-1] * n for _ in range(m)]
        visited[0][0] = k

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0)
        ]

        while queue:
            r, c, remaining, steps = queue.popleft()

            if r == m - 1 and c == n - 1:
                return steps

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n:

                    new_remaining = remaining - grid[nr][nc]

                    if new_remaining >= 0 and new_remaining > visited[nr][nc]:

                        visited[nr][nc] = new_remaining

                        queue.append((
                            nr,
                            nc,
                            new_remaining,
                            steps + 1
                        ))

        return -1
