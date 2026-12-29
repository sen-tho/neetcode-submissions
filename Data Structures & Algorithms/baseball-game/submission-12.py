class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []

        for c in operations:
            if c == "+":
                result = record[-1] + record[-2]
                record.append(result)
            elif c == "D":
                record.append(2*record[-1] if record else 0)
            elif c == "C":
                record.pop()
            else:
                record.append(int(c))
        res = 0
        while record:
            res += record.pop()
        return res