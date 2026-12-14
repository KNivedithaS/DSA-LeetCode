class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            c = target - nums[i]
            if c in nums[i + 1:]:
                return [i, nums.index(c,i+1)]
