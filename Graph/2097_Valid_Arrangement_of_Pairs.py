
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        # Find starting node
        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        # Hierholzer's Algorithm
        path = []

        def dfs(node):
            while graph[node]:
                nei = graph[node].pop()
                dfs(nei)

            path.append(node)

        dfs(start)

        # Reverse the path
        path.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
