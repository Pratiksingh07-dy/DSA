
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY
            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX
            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        # Step 1: Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group indices by connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Step 3: Sort characters within each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)

            # Step 4: Place smallest characters at smallest indices
            for i, char in zip(sorted(indices), chars):
                result[i] = char

        return ''.join(result)
