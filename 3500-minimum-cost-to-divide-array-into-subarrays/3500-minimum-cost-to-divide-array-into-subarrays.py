from itertools import accumulate
from math import inf
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)
    prefix_nums = [0] + list(accumulate(nums))
    prefix_cost = [0] + list(accumulate(cost))
    total_cost = prefix_cost[n]

    dp = [inf] * n + [0]
    for i in range(n - 1, -1, -1):
      for j in range(i, n):
        sub_cost = (
            prefix_nums[j + 1] * (prefix_cost[j + 1] - prefix_cost[i])
            + k * (total_cost - prefix_cost[i])
            + dp[j + 1]
        )
        if sub_cost < dp[i]:
          dp[i] = sub_cost

    return dp[0]