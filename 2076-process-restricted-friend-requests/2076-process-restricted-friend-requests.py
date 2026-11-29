from typing import List


class Solution:

  def friendRequests(
      self, n: int, restrictions: List[List[int]], requests: List[List[int]]
  ) -> List[bool]:
    parent = list(range(n))

    def find(x: int) -> int:
      while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
      return x

    ans = []
    for u, v in requests:
      ru, rv = find(u), find(v)
      if ru == rv:
        ans.append(True)
        continue

      valid = True
      for x, y in restrictions:
        rx, ry = find(x), find(y)
        if (rx == ru and ry == rv) or (rx == rv and ry == ru):
          valid = False
          break

      if valid:
        parent[ru] = rv
      ans.append(valid)

    return ans