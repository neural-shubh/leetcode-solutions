from typing import List

class Solution:
    def minDifficulty(self, jobDifficulty: List[int], d: int) -> int:
        n = len(jobDifficulty)

        if n < d:
            return -1

        INF = float('inf')

        dp = [INF] * n

        max_diff = 0

        for i in range(n):
            max_diff = max(max_diff, jobDifficulty[i])
            dp[i] = max_diff

        for day in range(2, d + 1):
            new_dp = [INF] * n

            for i in range(day - 1, n):
                max_diff = 0

                for j in range(i, day - 2, -1):
                    max_diff = max(
                        max_diff,
                        jobDifficulty[j]
                    )

                    new_dp[i] = min(
                        new_dp[i],
                        dp[j - 1] + max_diff
                    )

            dp = new_dp

        return dp[n - 1]