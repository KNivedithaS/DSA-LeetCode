class Solution(object):
    def countKeyChanges(self, s):
        """
        :type s: str
        :rtype: int
        """
        s1=s.lower()
        count=0
        i=1
        while i <len(s1):
            if s1[i-1]!=s1[i]:
                count+=1
            i+=1
        return count