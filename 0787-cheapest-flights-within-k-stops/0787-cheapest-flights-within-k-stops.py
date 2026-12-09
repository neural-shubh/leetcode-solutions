
from typing import List

class Solution:
    def findCheapestPrice(
        self,
        n: int,
        flights: List[List[int]],
        src: int,
        dst: int,
        k: int
    ) -> int:

        distance = [float('inf')] * n
        distance[src] = 0

        for _ in range(k + 1):

            temp = distance.copy()

            for u, v, price in flights:
                if distance[u] != float('inf'):
                    temp[v] = min(
                        temp[v],
                        distance[u] + price
                    )

            distance = temp

        if distance[dst] == float('inf'):
            return -1

        return distance[dst]
