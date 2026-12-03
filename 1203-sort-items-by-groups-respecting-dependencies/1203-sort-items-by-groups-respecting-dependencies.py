from collections import defaultdict, deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    # 1. Assign unique group IDs to items with group == -1
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # 2. Initialize graphs and in-degree arrays for both items and groups
    item_graph = defaultdict(list)
    item_indegree = [0] * n

    group_graph = defaultdict(list)
    group_indegree = [0] * group_id

    for curr in range(n):
      for prev in beforeItems[curr]:
        # Item-level dependency
        item_graph[prev].append(curr)
        item_indegree[curr] += 1

        # Group-level dependency (only if they belong to different groups)
        if group[prev] != group[curr]:
          group_graph[group[prev]].append(group[curr])
          group_indegree[group[curr]] += 1

    # Helper function for Kahn's Topological Sort
    def topological_sort(graph, indegree, total_nodes):
      queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
      sorted_order = []

      while queue:
        node = queue.popleft()
        sorted_order.append(node)
        for neighbor in graph[node]:
          indegree[neighbor] -= 1
          if indegree[neighbor] == 0:
            queue.append(neighbor)

      return sorted_order if len(sorted_order) == total_nodes else []

    # 3. Topologically sort both items and groups
    sorted_items = topological_sort(item_graph, item_indegree, n)
    sorted_groups = topological_sort(group_graph, group_indegree, group_id)

    # If either graph has a cycle, no valid ordering exists
    if not sorted_items or not sorted_groups:
      return []

    # 4. Bucket sorted items by their group to maintain intra-group order
    items_by_group = defaultdict(list)
    for item in sorted_items:
      items_by_group[group[item]].append(item)

    # 5. Assemble the final answer following the sorted group order
    result = []
    for grp in sorted_groups:
      result.extend(items_by_group[grp])

    return result
