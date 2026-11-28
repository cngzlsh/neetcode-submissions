class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # dp[i, m] is the LIS starting at index[i] with current maximum m
        dp = {}
        
        def dfs(i, m):
            if i == len(nums):
                return 0
            
            if (i, m) in dp:
                return dp[i,m]
            
            
            if nums[i] > m:
                # choose or not choose
                res = max(1 + dfs(i+1, nums[i]), dfs(i+1, m))
            else:
                res = dfs(i+1, m)
            
            dp[i, m] = res

            return dp[i,m]
        
        return dfs(0, -float('inf'))