class Solution:
    def climbStairs(self, n: int) -> int:
        possiblePaths = {n: 1}

        for i in range(n-1, -1, -1):
            count = 0
            if i+1 <= n:
                count += possiblePaths[i+1]

            if i+2 <= n:
                count += possiblePaths[i+2]

            possiblePaths[i] = count

        return possiblePaths[0]