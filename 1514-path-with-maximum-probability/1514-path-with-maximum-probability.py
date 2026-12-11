from typing import List
import heapq

class Solution:
    def maxProbability(
        self,
        n: int,
        edges: List[List[int]],
        succProb: List[float],
        start_node: int,
        end_node: int
    ) -> float:

        graph = [[] for _ in range(n)]

        for i, (u, v) in enumerate(edges):
            graph[u].append((v, succProb[i]))
            graph[v].append((u, succProb[i]))

        probability = [0.0] * n
        probability[start_node] = 1.0

        heap = [(-1.0, start_node)]

        while heap:
            prob, node = heapq.heappop(heap)
            prob = -prob

            if node == end_node:
                return prob

            if prob < probability[node]:
                continue

            for neighbor, edge_prob in graph[node]:
                new_prob = prob * edge_prob

                if new_prob > probability[neighbor]:
                    probability[neighbor] = new_prob
                    heapq.heappush(
                        heap,
                        (-new_prob, neighbor)
                    )

        return 0.0
