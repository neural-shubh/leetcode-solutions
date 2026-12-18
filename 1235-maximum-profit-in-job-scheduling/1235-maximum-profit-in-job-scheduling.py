from typing import List
from bisect import bisect_left

class Solution:
    def jobScheduling(
        self,
        startTime: List[int],
        endTime: List[int],
        profit: List[int]
    ) -> int:

        jobs = sorted(zip(startTime, endTime, profit))

        n = len(jobs)
        starts = [job[0] for job in jobs]

        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            start, end, earnings = jobs[i]

            next_job = bisect_left(starts, end, i + 1)

            take = earnings + dp[next_job]
            skip = dp[i + 1]

            dp[i] = max(take, skip)

        return dp[0]