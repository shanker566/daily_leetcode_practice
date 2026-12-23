class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = cur = nums[0]
        for val in nums[1:]:
            cur = max(val, cur + val)
            best = max(best, cur)
        return best 
