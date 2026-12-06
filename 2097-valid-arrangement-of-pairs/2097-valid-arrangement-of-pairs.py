from collections import defaultdict
from typing import List
class Solution:
  def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
    adj = defaultdict(list)
    in_deg = defaultdict(int)
    out_deg = defaultdict(int)
    for u, v in pairs:
      adj[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1
    start = pairs[0][0]
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break
    path = []
    stack = [start]
    while stack:
      u = stack[-1]
      if adj[u]:
        stack.append(adj[u].pop())
      else:
        path.append(stack.pop())
    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]