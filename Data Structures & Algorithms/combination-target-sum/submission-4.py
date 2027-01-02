class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = []
        sol = []
        n = len(nums)

        def backtracking(i, cur_sum):
            #2 base cases
            if cur_sum == target:
                res.append(sol[:])
                return

            if cur_sum > target or i == n:
                return


            #2 steps
            backtracking(i + 1, cur_sum)


            sol.append(nums[i])
            backtracking(i, cur_sum + nums[i])
            sol.pop()

        backtracking(0,0)
        return res
        