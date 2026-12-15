class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        res=num
        while res>9:
            sec=res%10
            fir=res/10
            res=fir+sec
        return res
