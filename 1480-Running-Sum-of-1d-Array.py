class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n = len(nums)
        r = [0] * n
        r[0] = nums[0]

        for i in range(1, n):
            r[i] = r[i-1] + nums[i]
        return r