
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count(grid, inverse):
            dp = [row[:] for row in grid]
            ans = 0

            if inverse:
                rows = range(1, m)
                direction = -1
            else:
                rows = range(m - 2, -1, -1)
                direction = 1

            for r in rows:
                for c in range(n):

                    if grid[r][c] == 0:
                        continue

                    # Get the next row to check
                    nr = r + direction

                    left = dp[nr][c - 1] if c > 0 else 0
                    middle = dp[nr][c]
                    right = dp[nr][c + 1] if c < n - 1 else 0

                    dp[r][c] = 1 + min(left, middle, right)

                    # Height 1 is not a valid pyramid
                    ans += dp[r][c] - 1

            return ans

        return count(grid, False) + count(grid, True)
