class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        max=1
        for x in sentences:
            st=x
            l=len(x.split())
            if max<l:
                max=l
        return max