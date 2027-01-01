class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        def solve(ip, op):
            if not ip:
                output.append(op)
                return

            op1 = op.copy()
            op2 = op.copy()
            op2.append(ip[0])
            ip = ip[1:]
            solve(ip, op1)
            solve(ip, op2)
            
        solve(nums, [])
        return output
        