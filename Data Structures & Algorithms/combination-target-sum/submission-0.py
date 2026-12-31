class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i,cur,total):

            if total == target:
                res.append(cur.copy())
                return
            if i >= len(nums) or total > target:
                return
            
            # include cur no and start with the current index
            cur.append(nums[i])
            dfs(i,cur,total + nums[i])
            cur.pop()

            # dont include curent no and start witht he next index

            dfs(i+1,cur,total)

        dfs(0,[],0)
        return res