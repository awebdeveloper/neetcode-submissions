class Solution:
    def rob(self, nums: List[int]) -> int:
        noOfHouses = len(nums)
        robbed = [0] * noOfHouses

        for i in range(noOfHouses):
            houseBut1 = robbed[i-2] if i-2 >= 0 else 0
            houseBut2 = robbed[i-3] if i-3 >= 0 else 0

            robbed[i] = nums[i] + max(houseBut1, houseBut2)

        return max(robbed)