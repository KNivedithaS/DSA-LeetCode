class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        text=set(sorted(sentence))
        if len(text)==26:
            return True
        return False
        