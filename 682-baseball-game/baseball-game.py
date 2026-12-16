class Solution:
    def calPoints(self, operations):
        temp= []
        for op in operations:
            if op == "C":
                temp.pop()
            elif op == "D":
                temp.append(2*temp[-1])
            elif op == "+":
                temp.append(temp[-1] +temp[-2])
            else:
                temp.append(int(op))
        return sum(temp)
        