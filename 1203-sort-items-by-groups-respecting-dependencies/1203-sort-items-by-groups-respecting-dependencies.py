from collections import deque
from typing import List
class Solution:
  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1
    item_adj = [[] for _ in range(n)]
    item_indegree = [0] * n
    group_adj = [set() for _ in range(group_id)]
    group_indegree = [0] * group_id
    for curr in range(n):
      for prev in beforeItems[curr]:
        item_adj[prev].append(curr)
        item_indegree[curr] += 1
        if group[prev] != group[curr] and group[curr] not in group_adj[group[prev]]:
          group_adj[group[prev]].add(group[curr])
          group_indegree[group[curr]] += 1
    def topo_sort(nodes: List[int], adj, indegree: List[int]) -> List[int]:
      q = deque(u for u in nodes if indegree[u] == 0)
      order = []
      while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
          indegree[v] -= 1
          if indegree[v] == 0:
            q.append(v)
      return order if len(order) == len(nodes) else []
    group_order = topo_sort(list(range(group_id)), group_adj, group_indegree)
    if not group_order:
      return []
    item_order = topo_sort(list(range(n)), item_adj, item_indegree)
    if not item_order:
      return []
    items_by_group = [[] for _ in range(group_id)]
    for item in item_order:
      items_by_group[group[item]].append(item)
    result = []
    for g in group_order:
      result.extend(items_by_group[g])
    return result