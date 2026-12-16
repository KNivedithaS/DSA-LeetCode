class Solution(object):
    def judgeCircle(self, moves):
        """
        :type moves: str
        :rtype: bool
        """
        s=s1=0
        for x in moves:
            if x=="U":
                s+=1
            if x=="D":
                s-=1
            if x=="L":
                s1+=1
            if x=="R":
                s1-=1
        return s==s1==0
        