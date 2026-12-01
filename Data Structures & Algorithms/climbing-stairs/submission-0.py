class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}


        def visit(stair: int) -> int:
            if stair in memo:
                return memo[stair]

            if stair == n:
                return 1

            if stair > n:
                return 0
            
            result = visit(stair+1) + visit(stair+2)
            memo[stair] = result
            return result

        return visit(0)