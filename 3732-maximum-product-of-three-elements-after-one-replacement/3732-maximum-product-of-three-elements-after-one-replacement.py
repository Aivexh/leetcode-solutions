from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        LIMIT = 10**5

        pair_products = [
            nums[n - 1] * nums[n - 2],
            nums[0] * nums[1],
            nums[0] * nums[n - 1],
        ]

        ans = max(abs(p) * LIMIT for p in pair_products)

        if n > 3:
            ans = max(
                ans,
                nums[n - 1] * nums[n - 2] * nums[n - 3],
                nums[0] * nums[1] * nums[n - 1],
            )

        return ans
