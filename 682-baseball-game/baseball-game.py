class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        temp=[]
        for x in operations:
            if x=="C":
               temp.pop()
            elif x=="D":
                temp.append(2*temp[-1])
            elif x=="+":
                temp.append(temp[-2]+temp[-1])
            else:
                temp.append(int(x))
        return sum(temp)

        