class Solution(object):
    def judgeCircle(self, moves):
        """
        :type moves: str
        :rtype: bool
        """
        n=moves
        if (n.count('L')- n.count('R'))==0 and  (n.count('D')- n.count('U'))==0:
            return True
        else:
            return False