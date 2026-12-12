class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        #coloring: array of -1 - not yet visited, 0 - red, 1 - blue
        colors = [-1] * len(graph)
        
        def dfs(node: int, prevColor: int):
            if colors[node] != -1:
                return

            color = 0
            if prevColor == 0:
                color = 1

            colors[node] = color

            for neightbor in graph[node]:
                if colors[neightbor] == -1:
                    dfs(neightbor, color)

        dfs(0, 0)

        for i in range(len(colors)):
            if colors[i] == -1:
                dfs(i, 0)

        print(colors)

        for i in range(len(graph)):
            neighbors = graph[i]

            for neightbor in neighbors:
                if colors[neightbor] == colors[i]:
                    return False

        return True
            
    #Time complexity O(V + E)
    #Space complexity O(V)

        
        