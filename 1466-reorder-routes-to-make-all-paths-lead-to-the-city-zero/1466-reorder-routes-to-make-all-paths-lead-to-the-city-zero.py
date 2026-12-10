from typing import List

class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:

        graph = [[] for _ in range(n)]

        for u, v in connections:
            graph[u].append((v, 1))

            graph[v].append((u, 0))

        visited = set()

        def dfs(node):
            visited.add(node)
            changes = 0

            for neighbor, cost in graph[node]:
                if neighbor not in visited:
                    changes += cost
                    changes += dfs(neighbor)

            return changes

        return dfs(0)
