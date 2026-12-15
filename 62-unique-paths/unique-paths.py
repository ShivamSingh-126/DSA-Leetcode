class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        # def solveRec(i,j):
        #     if i == m-1 or j == n-1:
        #         return 1
        #     if i < 0 or i >= m-1 or j < 0 or j >= n-1:
        #         return 0
            
        #     right = solveRec(i,j+1)
        #     down = solveRec(i+1,j)

        #     return down + right
        

        # return solveRec(0,0)

        def solveMem(i,j,dp):

            if i < 0 or i >= m or j < 0 or j >= n:
                return 0

            if i == m-1 or j == n-1:
                return 1
            
            if dp[i][j] != -1:
                return dp[i][j]

            right = solveMem(i,j+1,dp)
            down = solveMem(i+1,j,dp)

            dp[i][j] = down + right

            return  dp[i][j]
        
        dp = [[-1]*101 for _ in range(101)]
        return solveMem(0,0,dp)