
from functools import lru_cache

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        # Store prerequisites of each node
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        @lru_cache(None)
        def dp(mask):

            if mask == (1 << n) - 1:
                return 0

            pos = mask.bit_count() + 1
            ans = 0

            for i in range(n):

                # Check if node is not processed
                if mask & (1 << i):
                    continue

                # Check if all prerequisites are completed
                if (mask & pre[i]) == pre[i]:

                    ans = max(
                        ans,
                        score[i] * pos + dp(mask | (1 << i))
                    )

            return ans

        return dp(0)
