class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        output = []
        opening = closing = n
        def solve(opening, closing, op):
            if not opening and not closing:
                output.append("".join(op))
                return
            
            op1 = op.copy()
            op2 = op.copy()

            op1.append('(')
            op2.append(')')

            if opening:
                solve(opening - 1, closing, op1)
            if closing > opening:
                solve(opening, closing - 1, op2)
        solve(opening, closing, [])
        return output