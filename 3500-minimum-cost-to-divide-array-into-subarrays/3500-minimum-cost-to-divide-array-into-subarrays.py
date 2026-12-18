from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # 1-indexed prefix sums for cleaner range queries
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost_sum = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        for l in range(n - 1, -1, -1):
            # Sum of cost[l..n-1]
            suffix_cost = total_cost_sum - pref_cost[l]
            k_term = k * suffix_cost
            
            for r in range(l, n):
                subarray_cost_sum = pref_cost[r + 1] - pref_cost[l]
                curr = pref_nums[r + 1] * subarray_cost_sum + k_term + dp[r + 1]
                if curr < dp[l]:
                    dp[l] = curr
                    
        return dp[0]
