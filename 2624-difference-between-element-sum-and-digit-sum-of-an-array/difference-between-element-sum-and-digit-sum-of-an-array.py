class Solution(object):
    def differenceOfSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        esum,dsum=0,0
        for x in nums:
            esum+=x
            if x>9:
                res=x
                while res>0:
                    dsum += res % 10
                    res //= 10
            else:
                dsum+=x
        return abs(dsum-esum)

        