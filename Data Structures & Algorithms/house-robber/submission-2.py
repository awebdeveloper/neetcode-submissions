class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        top = len(nums)

        def visit(house: int) -> int:
            if house >= top:
                return 0

            if house in memo:
                return memo[house]

            result = nums[house] + max(visit(house + 2), visit(house + 3))
            memo[house] = result
            return result

        
        return max(visit(0), visit(1))