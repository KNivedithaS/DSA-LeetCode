class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        arr=[]
        for x in nums:
            arr.append(abs(x)**2)
        return sorted(arr)
        