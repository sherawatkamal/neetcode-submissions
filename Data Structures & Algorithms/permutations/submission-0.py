class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        output = []

        def solve(ip, op):
            if not ip:
                output.append(op)
                return
            for i in range(len(ip)):
                ip_temp = ip.copy()
                ip_temp.remove(ip[i])
                op_temp = op.copy()
                op_temp.append(ip[i])
                solve(ip_temp, op_temp)

        solve(nums, [])
        return output