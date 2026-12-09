from collections import defaultdict
from typing import List
class Solution:
  def matchReplacement(
      self, s: str, sub: str, mappings: List[List[str]]
  ) -> bool:
    allowed = defaultdict(set)
    for old_c, new_c in mappings:
      allowed[old_c].add(new_c)
    n, m = len(s), len(sub)
    for i in range(n - m + 1):
      for j in range(m):
        if s[i + j] != sub[j] and s[i + j] not in allowed[sub[j]]:
          break
      else:
        return True
    return False