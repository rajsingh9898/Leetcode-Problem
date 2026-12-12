from typing import List
class Solution:
  def maxProduct(self, nums: List[int]) -> int:
    LIMIT = 10**5
    s = sorted(nums)
    candidates = [
        (s[-1], s[-2]),
        (s[0], s[1]),
        (s[0], s[-1]),
    ]
    ans = float("-inf")
    for a, b in candidates:
      prod = a * b
      ans = max(ans, prod * LIMIT, prod * -LIMIT)
    return ans