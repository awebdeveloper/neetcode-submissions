class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        self.memo = {}
        self.top = len(cost)-1

        def visit(stair: int) -> int:
            if stair > self.top:
                return 0

            if stair == self.top:
                return cost[stair]

            if stair in self.memo:
                return self.memo[stair]

            
            result = min(visit(stair+1), visit(stair+2)) + cost[stair]
            self.memo[stair] = result
            return result

        
        return min(visit(0), visit(1))

       