class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()
        cnt = 0

        def dfs(node: int):
            visited.add(node)

            vertices = 1
            degree_sum = len(graph[node])

            for neighbor in graph[node]:
                if neighbor not in visited:
                    v, d = dfs(neighbor)
                    vertices += v
                    degree_sum += d

            return vertices, degree_sum

        for i in range(n):
            if i not in visited:
                vertices, degree_sum = dfs(i)

                if degree_sum == vertices * (vertices - 1):
                    cnt += 1

        return cnt

        