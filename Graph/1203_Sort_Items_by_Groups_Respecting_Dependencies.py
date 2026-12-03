
from typing import List
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Give every ungrouped item its own unique group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create item and group graphs
        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build both graphs
        for item in range(n):
            current_group = group[item]

            for prev in beforeItems[item]:
                prev_group = group[prev]

                if prev_group == current_group:
                    item_graph[prev].append(item)
                    item_indegree[item] += 1
                else:
                    group_graph[prev_group].append(current_group)
                    group_indegree[current_group] += 1

        # Topological sort helper
        def topo_sort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) == size:
                return order

            return []

        # Sort groups
        group_order = topo_sort(group_graph, group_indegree, m)

        if not group_order:
            return []

        # Sort items
        item_order = topo_sort(item_graph, item_indegree, n)

        if not item_order:
            return []

        # Collect sorted items by group
        group_items = defaultdict(list)

        for item in item_order:
            group_items[group[item]].append(item)

        # Combine groups in topological order
        result = []

        for g in group_order:
            result.extend(group_items[g])

        return result
