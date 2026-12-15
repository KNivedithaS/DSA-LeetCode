class Solution(object):
    def arraySign(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        p=1
        for x in nums:
            p*=x
        if p==0:
            return 0
        elif p>0:
            return 1
        else:
            return -1