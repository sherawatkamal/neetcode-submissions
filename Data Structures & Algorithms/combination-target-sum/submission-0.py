class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output = []
        def solve(ip, op):
            if sum(op) == target:
                output.append(op)
                return
            if sum(op) > target or not ip:
                return
            op1 = op.copy()
            op2 = op.copy()
            op2.append(ip[0])
            solve(ip[1:], op1)
            solve(ip, op2)
        solve(nums, [])
        return output
