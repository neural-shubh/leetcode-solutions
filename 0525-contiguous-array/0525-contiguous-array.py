from typing import List

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_seen = {0: -1}
        prefix_sum = 0
        result = 0

        for i, num in enumerate(nums):
            prefix_sum += 1 if num == 1 else -1

            if prefix_sum in first_seen:
                result = max(result, i - first_seen[prefix_sum])
            else:
                first_seen[prefix_sum] = i

        return result