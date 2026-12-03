class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if n == 1 or source == destination:
            return True
        
        visited = set()
        hashMap = defaultdict(list)

        for a, b in edges:
            hashMap[a].append(b)
            hashMap[b].append(a)

        return self.findPath(hashMap, source, destination, visited)

    def findPath(self, hashMap: dict, source: int, destination: int, visited: set) -> bool:
        if source in visited:
            return False

        visited.add(source)

        edges = hashMap[source]
        result = False
        for i in range(len(edges)):
            if destination == edges[i]:
                return True
            elif self.findPath(hashMap, edges[i], destination, visited):
                return True

        return False
            