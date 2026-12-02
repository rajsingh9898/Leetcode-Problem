from collections import defaultdict
from typing import List
class Solution:
  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))
    def find(x: int) -> int:
      while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
      return x
    for u, v in pairs:
      ru, rv = find(u), find(v)
      if ru != rv:
        parent[ru] = rv
    groups = defaultdict(list)
    for i in range(n):
      groups[find(i)].append(i)
    res = list(s)
    for indices in groups.values():
      chars = sorted(res[i] for i in indices)
      for idx, ch in zip(indices, chars):
        res[idx] = ch
    return "".join(res)