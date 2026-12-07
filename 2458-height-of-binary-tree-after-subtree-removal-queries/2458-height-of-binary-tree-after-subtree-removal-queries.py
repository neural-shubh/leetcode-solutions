
from typing import List, Optional

# LeetCode provides TreeNode.

class Solution:
    def treeQueries(
        self,
        root: Optional[TreeNode],
        queries: List[int]
    ) -> List[int]:

        depth = {}
        height = {}
        max1 = {}
        max2 = {}

        def dfs(node, level):
            if not node:
                return -1

            depth[node.val] = level

            left_height = dfs(node.left, level + 1)
            right_height = dfs(node.right, level + 1)

            height[node.val] = 1 + max(left_height, right_height)

            return height[node.val]

        dfs(root, 0)

        # Find the two largest subtree heights at each depth
        for node_val, level in depth.items():
            h = height[node_val]

            if level not in max1 or h > max1[level]:
                max2[level] = max1.get(level, -1)
                max1[level] = h

            elif h > max2.get(level, -1):
                max2[level] = h

        answer = []

        for q in queries:
            level = depth[q]

            if height[q] == max1[level]:
                remaining_height = max2.get(level, -1)
            else:
                remaining_height = max1[level]

            answer.append(level + remaining_height)

        return answer
