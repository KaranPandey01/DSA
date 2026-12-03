from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # 1. Assign unique group IDs to items with group == -1
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        # 2. Build item graph and group graph
        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_g = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_g = group[prev]
                if prev_g != curr_g:
                    group_graph[prev_g].append(curr_g)
                    group_indegree[curr_g] += 1

        def topo_sort(nodes: range, adj: dict[int, list[int]], indegree: list[int]) -> list[int]:
            deg = indegree[:]
            q = deque([u for u in nodes if deg[u] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return order if len(order) == len(nodes) else []

        sorted_items = topo_sort(range(n), item_graph, item_indegree)
        if not sorted_items:
            return []

        sorted_groups = topo_sort(range(total_groups), group_graph, group_indegree)
        if not sorted_groups:
            return []

        # 3. Bucket sorted items by group and assemble result
        grouped_items = defaultdict(list)
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        result = []
        for g in sorted_groups:
            result.extend(grouped_items[g])

        return result
