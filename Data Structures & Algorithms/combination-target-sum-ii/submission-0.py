class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        output = []
        candidates.sort()
        def solve(ip, op):
            if sum(op) == target:
                output.append(op)
                return
            if sum(op) > target or not ip:
                return
            op1 = op.copy()
            op2 = op.copy()
            op2.append(ip[0])
            solve(ip[1:], op2)
            
            i = 1
            while i < len(ip) and ip[0] == ip[i]:
                i += 1
            solve(ip[i:], op1)
        solve(candidates, [])
        return output