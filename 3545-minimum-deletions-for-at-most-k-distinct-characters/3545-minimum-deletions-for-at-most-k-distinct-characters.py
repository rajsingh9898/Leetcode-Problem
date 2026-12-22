from collections import Counter


class Solution:

  def minDeletion(self, s: str, k: int) -> int:
    freq = sorted(Counter(s).values())
    if len(freq) <= k:
      return 0
    return sum(freq[: len(freq) - k])