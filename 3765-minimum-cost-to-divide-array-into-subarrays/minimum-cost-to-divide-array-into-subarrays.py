from itertools import accumulate
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)

    # Prefix sums for nums and cost (1-indexed padding for clean range sums)
    pref_nums = list(accumulate(nums, initial=0))
    pref_cost = list(accumulate(cost, initial=0))
    total_cost = pref_cost[n]

    # dp[i] = minimum cost to partition subarray nums[i..n-1]
    dp = [float('inf')] * (n + 1)
    dp[n] = 0

    for i in range(n - 1, -1, -1):
      # Pre-charge the +k penalty across all remaining elements from i to n-1
      suffix_penalty = k * (total_cost - pref_cost[i])

      for j in range(i, n):
        subarray_cost = pref_nums[j + 1] * (pref_cost[j + 1] - pref_cost[i])
        dp[i] = min(dp[i], subarray_cost + suffix_penalty + dp[j + 1])

    return dp[0]
