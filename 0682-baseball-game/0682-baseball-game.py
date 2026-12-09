class Solution:
    def calPoints(self, operations: list[str]) -> int:
        r=[]
        for op in operations:
            if op =='+':
                r.append(r[-1]+r[-2])
            elif op=="D":
                r.append(2*r[-1])
            elif op=="C":
                r.pop()
            else:
                r.append(int(op))
        print(operations[-2])
        return sum(r)