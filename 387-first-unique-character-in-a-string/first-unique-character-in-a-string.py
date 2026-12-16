class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        c ={}
        for char in s:
            c[char] = c.get(char, 0) + 1
        for i, char in enumerate(s):
            if c[char] == 1:
                return i  
        return -1