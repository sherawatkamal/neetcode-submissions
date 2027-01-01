class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()
        def solve(ip, op):
            if not ip:
                output.append(op)
                return
            op1 = op.copy()
            op2 = op.copy()
            op2.append(ip[0])
            solve(ip[1:], op2)
            i = 1
            while i < len(ip) and ip[0] == ip[i]:
                i += 1
            solve(ip[i:], op1)
        solve(nums, [])
        return output