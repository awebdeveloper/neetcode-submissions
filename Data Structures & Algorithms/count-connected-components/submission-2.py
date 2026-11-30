class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        processed = set()
        visited = set()
        graphs = 0

        edgesHash =  { i:[] for i in range(n) }
        for e1, e2 in edges:
            edgesHash[e1] += [e2]
            edgesHash[e2] += [e1]


        def visit(node: int) -> None:
            # ignore cycles or in processed
            if node in visited or node in processed:
                return
            
            visited.add(node)
            for nextNode in edgesHash[node]:
                visit(nextNode)
            visited.remove(node)
            processed.add(node)


        for node in range(n):
            if node in processed:
                continue

            graphs += 1
            visit(node)

        return graphs

