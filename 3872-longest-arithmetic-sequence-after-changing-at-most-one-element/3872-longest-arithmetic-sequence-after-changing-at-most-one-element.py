from typing import List


class Solution:

  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)

    # left[i]: length of longest arithmetic subarray ending at i
    left = [1] * n
    left[1] = 2
    for i in range(2, n):
      if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
        left[i] = left[i - 1] + 1
      else:
        left[i] = 2

    # right[i]: length of longest arithmetic subarray starting at i
    right = [1] * n
    right[n - 2] = 2
    for i in range(n - 3, -1, -1):
      if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
        right[i] = right[i + 1] + 1
      else:
        right[i] = 2

    # Base answer: max existing arithmetic length, or 3 (since n >= 4)
    ans = max(max(left), 3)

    for i in range(n):
      # 1. Extend arithmetic subarray from the left by replacing nums[i]
      if i > 0:
        ans = max(ans, left[i - 1] + 1)

      # 2. Extend arithmetic subarray from the right by replacing nums[i]
      if i < n - 1:
        ans = max(ans, right[i + 1] + 1)

      # 3. Bridge left and right subarrays across nums[i]
      if 0 < i < n - 1:
        diff = nums[i + 1] - nums[i - 1]
        if diff % 2 == 0:
          d = diff // 2
          L = (
              left[i - 1]
              if (i >= 2 and nums[i - 1] - nums[i - 2] == d)
              else 1
          )
          R = (
              right[i + 1]
              if (i <= n - 3 and nums[i + 2] - nums[i + 1] == d)
              else 1
          )
          ans = max(ans, L + 1 + R)

    return ans