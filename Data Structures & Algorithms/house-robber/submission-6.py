class Solution:
    def rob(self, nums: List[int]) -> int:
        maxRobbedTillBut1, maxRobbedTillPrev = 0, 0

        for i in nums:
            newMax = max(maxRobbedTillBut1 + i, maxRobbedTillPrev)
            maxRobbedTillBut1 = maxRobbedTillPrev
            maxRobbedTillPrev = newMax

        return maxRobbedTillPrev