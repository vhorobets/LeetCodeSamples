class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: list[int], rightChild: list[int]) -> bool:
        parents = [-1] * n

        for i in range(n):
            if leftChild[i] != -1:
                if parents[leftChild[i]] != -1:
                    return False
                parents[leftChild[i]] = i

            if rightChild[i] != -1:
                if parents[rightChild[i]] != -1:
                    return False
                parents[rightChild[i]] = i

        root = None
        for i in range(n):
            if parents[i] == -1:
                if root is None:
                    root = i
                else:
                    return False

        if root is None:
            return False

        visited = {root}
        stack = [root]

        while stack:
            current = stack.pop()

            for child in (leftChild[current], rightChild[current]):
                if child != -1 and child not in visited:
                    visited.add(child)
                    stack.append(child)

        return len(visited) == n