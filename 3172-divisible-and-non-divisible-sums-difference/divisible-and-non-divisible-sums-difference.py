class Solution(object):
    def differenceOfSums(self, n, m):
        """
        :type n: int
        :type m: int
        :rtype: int
        """
        s1,s2=0,0
        for i in range(n+1):
            if i%m==0:
                s1+=i
            else:
                s2+=i
        return s2-s1
        