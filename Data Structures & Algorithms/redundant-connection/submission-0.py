class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        cycles  = set()
        visited = set()

        edgeHash = {}
        for n1, n2 in edges:
            edgeHash[n1] = edgeHash.get(n1, []) + [n2]
            edgeHash[n2] = edgeHash.get(n2, []) + [n1]


        def getCycles(node: int, prev: list) -> bool: 
            if node in visited:
                cycleStart = prev.index(node)
                cycles.update(prev[cycleStart:])
                return False

            visited.add(node)
            for nextNode in edgeHash[node]:
                if prev and prev[-1] == nextNode:
                    continue

                if getCycles(nextNode, prev + [node]) == False:
                    return False
            visited.remove(node)
            return True


        getCycles(edges[0][0], [])

        removeEdge = []
        for n1,n2 in edges:
            if n1 in cycles and n2 in cycles:
                removeEdge = [n1, n2]

        return removeEdge


