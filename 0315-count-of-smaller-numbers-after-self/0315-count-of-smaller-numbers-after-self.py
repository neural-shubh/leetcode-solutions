from typing import List

class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        values = sorted(set(nums))
        rank = {num: i + 1 for i, num in enumerate(values)}

        n = len(values)
        tree = [0] * (n + 1)

        def update(i):
            while i <= n:
                tree[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += tree[i]
                i -= i & -i

            return total

        result = []

        for num in reversed(nums):
            r = rank[num]
            result.append(query(r - 1))
            update(r)

        return result[::-1]