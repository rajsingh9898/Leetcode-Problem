class Solution:
  def appealSum(self, s: str) -> int:
    last = [-1] * 26
    total = 0
    cur = 0
    for i, ch in enumerate(s):
      idx = ord(ch) - 97
      cur += i - last[idx]
      last[idx] = i
      total += cur
    return total