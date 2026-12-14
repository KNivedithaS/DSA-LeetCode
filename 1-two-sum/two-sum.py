class Solution(object):
    def twoSum(self, nums, target):
        num_index = {}
        result = []
        for i in range(len(nums)):
            current = nums[i] 
            remaining = target - nums[i]
            if remaining in num_index:
                rem_index = num_index[remaining]
                result.append(i)
                result.append(rem_index)
                return result
            num_index[current] = i 
