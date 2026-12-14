from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_one_direction(rows) -> int:
            dp = [[0] * n for _ in range(m)]
            total = 0
            for idx, r in enumerate(rows):
                prev_r = rows[idx - 1] if idx > 0 else None
                for c in range(n):
                    if grid[r][c] == 1:
                        if prev_r is not None and 0 < c < n - 1:
                            dp[r][c] = 1 + min(
                                dp[prev_r][c - 1],
                                dp[prev_r][c],
                                dp[prev_r][c + 1],
                            )
                        else:
                            dp[r][c] = 1
                        if dp[r][c] > 1:
                            total += dp[r][c] - 1
            return total

        # Bottom-to-top for regular pyramids; top-to-bottom for inverse pyramids
        regular = count_one_direction(range(m - 1, -1, -1))
        inverse = count_one_direction(range(m))
        return regular + inverse
