class Solution:
    def checkDigit(self, x):
        if x.isdigit():
            return True

        if x[0] == "-" and x[1:].isdigit():
            return True

        return False

    def calPoints(self, operations: List[str]) -> int:
        stack = []
        total = 0
        for o in operations:
            if self.checkDigit(o):
                stack.append(int(o))
                total += stack[-1]

            elif o == "+":
                x = stack[-1] + stack[-2]
                stack.append(x)
                total += x

            elif o == "D":
                x = 2 * stack[-1]
                stack.append(x)
                total += x

            elif o == "C":
                x = stack.pop()
                total -= x

        return total