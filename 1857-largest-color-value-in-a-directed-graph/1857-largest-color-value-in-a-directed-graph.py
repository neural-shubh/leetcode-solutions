from typing import List
from collections import deque

class Solution:
    def largestPathValue(self, colors: str, edges: List[List[int]]) -> int:
        n = len(colors)

        graph = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1

        dp = [[0] * 26 for _ in range(n)]

        queue = deque()

        for i in range(n):
            if indegree[i] == 0:
                queue.append(i)

        visited = 0
        answer = 0

        while queue:
            node = queue.popleft()
            visited += 1

            color_index = ord(colors[node]) - ord('a')

            dp[node][color_index] += 1

            answer = max(answer, max(dp[node]))

            for neighbor in graph[node]:

                for c in range(26):
                    dp[neighbor][c] = max(
                        dp[neighbor][c],
                        dp[node][c]
                    )

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        if visited != n:
            return -1

        return answer
