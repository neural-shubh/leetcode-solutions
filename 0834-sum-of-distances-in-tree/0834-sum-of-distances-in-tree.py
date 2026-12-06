
from typing import List

class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        parent = [-1] * n
        order = [0]

        for node in order:
            for neighbor in graph[node]:
                if neighbor != parent[node]:
                    parent[neighbor] = node
                    order.append(neighbor)

        count = [1] * n
        answer = [0] * n

        for node in reversed(order[1:]):
            p = parent[node]

            count[p] += count[node]
            answer[p] += answer[node] + count[node]

        for node in order[1:]:
            p = parent[node]
            answer[node] = answer[p] + n - 2 * count[node]

        return answer
