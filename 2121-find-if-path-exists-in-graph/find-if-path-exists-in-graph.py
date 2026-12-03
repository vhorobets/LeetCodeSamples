class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if n == 1 or source == destination:
            return True
        
        visited = set()
        hashMap = defaultdict(list)

        for u, v in edges:
            hashMap[u].append(v)
            hashMap[v].append(u)

        stack = [source]

        while stack:
            current = stack.pop()

            if current in visited:
                continue

            visited.add(current)

            for neighbor in hashMap[current]:
                if neighbor == destination:
                    return True
                elif neighbor not in visited:
                    stack.append(neighbor)

        return False
            