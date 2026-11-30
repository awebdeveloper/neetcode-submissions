class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        processed = set()
        visited = set()

        edgeHash = { i:[] for i in range(n) }
        for e1, e2 in edges:
            edgeHash[e1] += [e2]
            edgeHash[e2] += [e1]


        def detectCycle(node: int, prev: int) -> bool:
            # cycle detected
            if node in visited:
                return True

            # visit all edges except prev
            visited.add(node)
            for connectedNode in edgeHash[node]:
                # skip going back
                if connectedNode == prev:
                    continue

                # terminate on cycle
                if detectCycle(connectedNode, node) == True:
                    return True
            visited.remove(node)
            processed.add(node)
            return False


        if len(edges) > n - 1:
            return False

        if n == 1:
            return True

        detectCycle(edges[0][0], None)

        return len(processed) == n