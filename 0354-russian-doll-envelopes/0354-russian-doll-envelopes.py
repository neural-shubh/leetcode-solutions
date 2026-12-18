from typing import List
from bisect import bisect_left

class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))

        heights = [env[1] for env in envelopes]

        lis = []

        for h in heights:
            pos = bisect_left(lis, h)

            if pos == len(lis):
                lis.append(h)
            else:
                lis[pos] = h

        return len(lis)