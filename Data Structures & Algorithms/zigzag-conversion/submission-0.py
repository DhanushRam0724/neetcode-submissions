class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        ans_list = [[""] for _ in range(numRows)]
        row = 0
        step = 1

        for ch in s:
            ans_list[row] += ch

            if row == 0:
                step = 1
            elif row >= numRows - 1:
                step = -1

            row += step

        ans = ""
        for c in ans_list:
            ans += "".join(c)

        return ans