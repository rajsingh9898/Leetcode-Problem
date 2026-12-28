from typing import List


class Solution:

  def minLights(self, lights: List[int]) -> int:
    n = len(lights)
    diff = [0] * (n + 1)

    for i, v in enumerate(lights):
      if v > 0:
        l = max(0, i - v)
        r = min(n - 1, i + v)
        diff[l] += 1
        diff[r + 1] -= 1

    ans = 0
    cur = 0
    i = 0
    while i < n:
      cur += diff[i]
      if cur > 0:
        i += 1
      else:
        ans += 1
        if i + 1 < n:
          cur += diff[i + 1]
        if i + 2 < n:
          cur += diff[i + 2]
        i += 3

    return ans