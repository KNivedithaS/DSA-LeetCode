class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        res=num
        c=0
        while res>0:
            temp=res%10
            res=res/10
            if num%temp==0:
                c+=1
        return c