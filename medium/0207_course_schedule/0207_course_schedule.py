from collections import deque

WHITE = 0
GREY = 1
BLACK = 2

class GraphNode:
    def __init__(self, index):
        self.out_neighbors = []
        self.in_neighbors: list[GraphNode] = []
        self.index = index
        self.color = WHITE

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        g = [GraphNode(i) for i in range(numCourses)]
        for pr in prerequisites:
            if pr[0] == pr[1]:
                return False
            g[pr[1]].out_neighbors.append(g[pr[0]])  # bi -> ai
            g[pr[0]].in_neighbors.append(g[pr[1]])
        return self.bfs_kahn_solution(g)


    def dfs_3color_solution(self, g: list[GraphNode]) -> bool:
        def dfs(node: GraphNode) -> bool:
            if node.color == BLACK:
                return True
            if node.color == GREY:
                return False
            node.color = GREY
            for n in node.out_neighbors:
                if not dfs(n):
                    return False
            node.color = BLACK
            return True
        ans = True
        for n in g:
            if n.color == WHITE:
                ans = ans and dfs(n)
        return ans


    def bfs_kahn_solution(self, g: list[GraphNode]) -> bool:
        dq = deque()
        for n in g:
            if len(n.in_neighbors) == 0:
                dq.append(n)
        count = 0
        while dq:
            current: GraphNode = dq.popleft()
            count += 1
            for n in current.out_neighbors:
                n.in_neighbors.remove(current)
                if len(n.in_neighbors) == 0:
                    dq.append(n)

        return count == len(g)