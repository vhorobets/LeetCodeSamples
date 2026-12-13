class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        graph = defaultdict(list) #adjacency list

        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)

        cnt = 0 #number of isolated computers groups
        visited = set()

        def dfs(computer: int):
            if computer in visited:
                return

            visited.add(computer)

            for neighbor in graph[computer]:
                if neighbor not in visited:
                    dfs(neighbor)

        for i in range(n):
            if i not in visited:
                cnt += 1
                dfs(i)

        #-----------------------------------------------------
        #we have n - computers
        #we have len(connections) - cabels
        #we need n - 1 cabels to connect all computers
        #we need cnt - 1 additional cabel

        print(f"groups: {cnt}, connections: {len(connections)}")

        if n - 1 > len(connections):
            print(1)
            return -1 #we do not have enough cabels any way

        if cnt - 1 > len(connections):
            print(2)
            return -1 #we do not have enough cabels

        return cnt - 1
