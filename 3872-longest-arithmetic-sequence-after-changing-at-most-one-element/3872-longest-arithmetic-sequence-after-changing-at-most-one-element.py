from typing import List
class Solution:
  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)
    d = [0] * n
    for i in range(1, n):
      d[i] = nums[i] - nums[i - 1]

    left = [2] * n
    right = [2] * n
    left[0] = right[n - 1] = 1
    for i in range(2, n):
      if d[i] == d[i - 1]:
        left[i] = left[i - 1] + 1
    for i in range(n - 3, -1, -1):
      if d[i + 1] == d[i + 2]:
        right[i] = right[i + 1] + 1
    ans = max(left)
    ans = max(ans, right[1] + 1, left[n - 2] + 1)
    for i in range(1, n - 1):
      ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
      diff = nums[i + 1] - nums[i - 1]
      if diff % 2 == 0:
        half = diff // 2
        length = 3
        if i > 1 and d[i - 1] == half:
          length += left[i - 1] - 1
        if i < n - 2 and d[i + 2] == half:
          length += right[i + 1] - 1
        ans = max(ans, length)
    return ans