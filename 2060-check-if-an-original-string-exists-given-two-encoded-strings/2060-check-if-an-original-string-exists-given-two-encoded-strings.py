from functools import cache
class Solution:
  def possiblyEquals(self, s1: str, s2: str) -> bool:
    n1, n2 = len(s1), len(s2)
    def get_lengths(s: str, start: int):
      val = 0
      i = start
      while i < len(s) and s[i].isdigit():
        val = val * 10 + int(s[i])
        i += 1
        yield val, i
    @cache
    def dfs(i: int, j: int, diff: int) -> bool:
      if i == n1 and j == n2:
        return diff == 0
      if i < n1 and s1[i].isdigit():
        for val, ni in get_lengths(s1, i):
          if dfs(ni, j, diff + val):
            return True
        return False
      if j < n2 and s2[j].isdigit():
        for val, nj in get_lengths(s2, j):
          if dfs(i, nj, diff - val):
            return True
        return False
      if diff > 0:
        return j < n2 and dfs(i, j + 1, diff - 1)
      if diff < 0:
        return i < n1 and dfs(i + 1, j, diff + 1)
      return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
    return dfs(0, 0, 0)