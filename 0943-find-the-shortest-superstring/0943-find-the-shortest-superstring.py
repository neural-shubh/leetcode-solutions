from typing import List

class Solution:
    def shortestSuperstring(self, words: List[str]) -> str:
        n = len(words)

        overlap = [[0] * n for _ in range(n)]

        for i in range(n):
            for j in range(n):
                if i == j:
                    continue

                limit = min(len(words[i]), len(words[j]))

                for k in range(limit, 0, -1):
                    if words[i][-k:] == words[j][:k]:
                        overlap[i][j] = k
                        break

        size = 1 << n
        dp = [[-1] * n for _ in range(size)]
        parent = [[-1] * n for _ in range(size)]

        for i in range(n):
            dp[1 << i][i] = 0

        for mask in range(size):
            for i in range(n):
                if dp[mask][i] == -1:
                    continue

                for j in range(n):
                    if mask & (1 << j):
                        continue

                    new_mask = mask | (1 << j)
                    value = dp[mask][i] + overlap[i][j]

                    if value > dp[new_mask][j]:
                        dp[new_mask][j] = value
                        parent[new_mask][j] = i

        full_mask = size - 1
        last = max(range(n), key=lambda i: dp[full_mask][i])

        order = []
        mask = full_mask
        curr = last

        while curr != -1:
            order.append(curr)
            prev = parent[mask][curr]
            mask ^= (1 << curr)
            curr = prev

        order.reverse()

        result = words[order[0]]

        for i in range(1, n):
            prev = order[i - 1]
            curr = order[i]

            result += words[curr][overlap[prev][curr]:]

        return result