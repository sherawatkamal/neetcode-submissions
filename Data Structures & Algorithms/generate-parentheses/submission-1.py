class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        output = []
        opening = closing = n
        def solve(opening, closing, op):
            if not opening and not closing:
                output.append("".join(op))
                return
            if opening:
                op1 = op.copy()
                op1.append('(')
                solve(opening - 1, closing, op1)
            if closing > opening:
                op2 = op.copy()
                op2.append(')')
                solve(opening, closing - 1, op2)
        solve(opening, closing, [])
        return output