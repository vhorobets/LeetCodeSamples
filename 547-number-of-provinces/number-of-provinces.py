class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        cnt = 0
        visited = set()

        #dfs cacl only cities in one province
        def dfs(city: int):
            if city in visited:
                return

            visited.add(city)

            for j in range(n):
                if isConnected[city][j] == 1 and city != j:
                    dfs(j)

        #outer loop to cover all
        for i in range(n):
            if i not in visited:
                cnt += 1
                dfs(i)

        return cnt
