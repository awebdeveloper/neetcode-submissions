class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        costToReach = [0] * (len(cost) + 1)

        for i in range(2, len(cost) + 1):
            costToReach[i] = min(
                costToReach[i - 1] + cost[i - 1],
                costToReach[i - 2] + cost[i - 2],
            )

        return costToReach[-1]