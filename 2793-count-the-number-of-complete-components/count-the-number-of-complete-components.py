class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list) #adjacency list

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        #----------------------------------------------

        visited_groups = defaultdict(set)

        #building groups
        def buildGroupDfs(node: int):
            if node in visited_groups:
                return

            visited_groups[node].add(node)
            visited_groups[node].update(graph[node])
            
            for neightbor in graph[node]:
                buildGroupDfs(neightbor)

        for i in range(n):
            buildGroupDfs(i)

        #-----------------------------------------------
        print(visited_groups)
        cnt = 0

        check = [-1] * n

        for i in range(n):
            if check[i] != -1:
                continue # we already check this node

            if len(visited_groups[i]) == 1: #edge case, only one node
                cnt += 1
                check[i] = 1
                continue

            #need to check group
            group = visited_groups[i]
            non_completed_found = False
            for node in group:
                check[node] = 1
                if visited_groups[node] != group:
                    non_completed_found = True
                    break
            
            if not non_completed_found:
                cnt += 1

        return cnt