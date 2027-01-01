class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) < 2:
            return 0
        nums.sort()
        m = 0
        for i in range(1, len(nums)):
            gap = nums[i] - nums[i - 1]
            m = max(m, gap)
        return m